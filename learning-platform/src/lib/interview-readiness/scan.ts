import fs from 'node:fs';
import path from 'node:path';
import { DOMAIN_META, type DomainId } from '../curriculum/types';
import { humanizeTitle, isReadmeFile, slugifySegment } from '../curriculum/slug';
import { parseFrontmatter, titleFromMarkdownBody } from './frontmatter';
import {
  getIrRoot,
  practiceDocHref,
  practiceDomainHref,
  practiceLayerHref,
  practicePackHref,
} from './paths';
import {
  PRACTICE_DOMAIN_ORDER,
  PRACTICE_LAYER_META,
  type PracticeArtifact,
  type PracticeDomainGroup,
  type PracticeGraph,
  type PracticeLayer,
  type PracticeLayerId,
} from './types';
import { loadCuratedMap } from './yaml-maps';

let cached: PracticeGraph | null = null;

function listEntries(dir: string): fs.Dirent[] {
  if (!fs.existsSync(dir)) return [];
  return fs.readdirSync(dir, { withFileTypes: true });
}

function isDomainId(value: string): value is DomainId {
  return (PRACTICE_DOMAIN_ORDER as string[]).includes(value.toUpperCase());
}

function naturalPackOrder(id: string): number {
  const match = id.match(/^(?:LAB|SD|CSD|PS|DBG)-(\d+)/i);
  if (!match) return 9999;
  const prefix = id.split('-')[0].toUpperCase();
  const prefixRank =
    prefix === 'LAB' ? 0 : prefix === 'SD' ? 1 : prefix === 'CSD' ? 2 : prefix === 'PS' ? 3 : 4;
  return prefixRank * 1000 + Number(match[1]);
}

function chapterOrder(fileName: string): number {
  const match = fileName.match(/^[A-Za-z]+-(\d+)/);
  return match ? Number(match[1]) : 999;
}

function loadMarkdownMeta(absPath: string): {
  title: string;
  mode?: string;
  artifactType?: string;
  difficulty?: string;
  domains?: string[];
  labId?: string;
} {
  const source = fs.readFileSync(absPath, 'utf8');
  const { data, body } = parseFrontmatter(source);
  const stem = path.basename(absPath).replace(/\.md$/i, '');
  return {
    title: titleFromMarkdownBody(body, humanizeTitle(stem)),
    mode: data.mode,
    artifactType: data.artifactType,
    difficulty: data.difficulty,
    domains: data.domains,
    labId: data.labId,
  };
}

function scanDomainSheets(
  layer: 'cheatsheets' | 'interview',
  domainId: DomainId,
  irRoot: string,
): PracticeDomainGroup {
  const domainSlug = domainId.toLowerCase();
  const folder = path.join(irRoot, layer, domainId);
  const href = practiceDomainHref(layer, domainSlug);
  const artifacts: PracticeArtifact[] = [];

  for (const entry of listEntries(folder)) {
    if (!entry.isFile()) continue;
    if (!/\.md$/i.test(entry.name)) continue;
    if (isReadmeFile(entry.name)) continue;
    // Skip obvious legacy / index noise
    if (/^(index|legacy|old|template)/i.test(entry.name)) continue;
    // Require DOMAIN-NN-… stems (drops unprefixed legacy banks/sheets)
    if (!/^[a-z]{2,4}-\d+/i.test(entry.name)) continue;

    const absPath = path.join(folder, entry.name);
    const stem = entry.name.replace(/\.md$/i, '');
    const slug = slugifySegment(stem);
    const meta = loadMarkdownMeta(absPath);
    const relativePath = path.relative(irRoot, absPath).replace(/\\/g, '/');
    const docHref = practiceDocHref(layer, domainSlug, slug);

    artifacts.push({
      id: `${layer}/${domainId}/${slug}`,
      title: meta.title,
      slug,
      href: docHref,
      absPath,
      relativePath,
      layer,
      mode: meta.mode ?? PRACTICE_LAYER_META[layer].mode,
      artifactType: meta.artifactType,
      domainId,
      domains: meta.domains,
      difficulty: meta.difficulty,
    });
  }

  artifacts.sort(
    (a, b) =>
      chapterOrder(path.basename(a.absPath)) - chapterOrder(path.basename(b.absPath)) ||
      a.title.localeCompare(b.title),
  );

  return {
    id: domainId,
    slug: domainSlug,
    name: DOMAIN_META[domainId].name,
    href,
    artifacts,
  };
}

function curatedToArtifacts(
  layer: 'labs' | 'system-design' | 'project-stories' | 'debugging',
  entries: ReturnType<typeof loadCuratedMap>,
  irRoot: string,
): PracticeArtifact[] {
  const artifacts: PracticeArtifact[] = [];

  for (const entry of entries) {
    const meta = loadMarkdownMeta(entry.readmeAbsPath);
    const slug = slugifySegment(entry.id);
    const href = practicePackHref(layer, slug);
    const relativePath = path.relative(irRoot, entry.readmeAbsPath).replace(/\\/g, '/');
    const domainIds = (entry.domains ?? meta.domains ?? [])
      .map((d) => d.toUpperCase())
      .filter(isDomainId);

    artifacts.push({
      id: entry.id,
      title: entry.title || meta.title,
      slug,
      href,
      absPath: entry.readmeAbsPath,
      relativePath,
      layer,
      mode: meta.mode ?? PRACTICE_LAYER_META[layer].mode,
      artifactType: meta.artifactType,
      domainId: domainIds[0],
      domains: entry.domains ?? meta.domains,
      difficulty: entry.difficulty ?? meta.difficulty,
      summary: entry.track,
    });
  }

  artifacts.sort((a, b) => naturalPackOrder(a.id) - naturalPackOrder(b.id) || a.title.localeCompare(b.title));
  return artifacts;
}

export function getPracticeGraph(): PracticeGraph {
  if (cached) return cached;

  const irRoot = getIrRoot();
  const byHref: Record<string, PracticeArtifact> = {};

  const sheetDomains = PRACTICE_DOMAIN_ORDER.map((id) => scanDomainSheets('cheatsheets', id, irRoot)).filter(
    (d) => d.artifacts.length > 0,
  );
  const interviewDomains = PRACTICE_DOMAIN_ORDER.map((id) =>
    scanDomainSheets('interview', id, irRoot),
  ).filter((d) => d.artifacts.length > 0);

  const labs = curatedToArtifacts(
    'labs',
    loadCuratedMap('lab-map.yaml', ['lab_id'], ['core_labs', 'optional_labs', 'existing_seeds']),
    irRoot,
  );
  const systemDesign = curatedToArtifacts(
    'system-design',
    loadCuratedMap('system-design-map.yaml', ['sd_id'], ['packs']),
    irRoot,
  );
  const projectStories = curatedToArtifacts(
    'project-stories',
    loadCuratedMap('project-story-map.yaml', ['ps_id'], ['packs']),
    irRoot,
  );
  const debugging = curatedToArtifacts(
    'debugging',
    loadCuratedMap('debugging-map.yaml', ['dbg_id'], ['packs']),
    irRoot,
  );

  const layers: PracticeLayer[] = (
    [
      {
        id: 'cheatsheets' as const,
        ...PRACTICE_LAYER_META.cheatsheets,
        href: practiceLayerHref('cheatsheets'),
        domains: sheetDomains,
      },
      {
        id: 'interview' as const,
        ...PRACTICE_LAYER_META.interview,
        href: practiceLayerHref('interview'),
        domains: interviewDomains,
      },
      {
        id: 'labs' as const,
        ...PRACTICE_LAYER_META.labs,
        href: practiceLayerHref('labs'),
        artifacts: labs,
      },
      {
        id: 'system-design' as const,
        ...PRACTICE_LAYER_META['system-design'],
        href: practiceLayerHref('system-design'),
        artifacts: systemDesign,
      },
      {
        id: 'project-stories' as const,
        ...PRACTICE_LAYER_META['project-stories'],
        href: practiceLayerHref('project-stories'),
        artifacts: projectStories,
      },
      {
        id: 'debugging' as const,
        ...PRACTICE_LAYER_META.debugging,
        href: practiceLayerHref('debugging'),
        artifacts: debugging,
      },
    ] satisfies PracticeLayer[]
  );

  for (const layer of layers) {
    for (const domain of layer.domains ?? []) {
      for (const art of domain.artifacts) byHref[art.href] = art;
    }
    for (const art of layer.artifacts ?? []) byHref[art.href] = art;
  }

  const counts = layers
    .map((l) => {
      const n =
        (l.artifacts?.length ?? 0) + (l.domains?.reduce((s, d) => s + d.artifacts.length, 0) ?? 0);
      return `${l.id}=${n}`;
    })
    .join(' ');
  console.log(`[practice] ${counts}`);

  cached = { layers, byHref };
  return cached;
}

export function getPracticeLayer(id: PracticeLayerId): PracticeLayer | undefined {
  return getPracticeGraph().layers.find((l) => l.id === id);
}

export function getPracticeArtifact(href: string): PracticeArtifact | undefined {
  return getPracticeGraph().byHref[href];
}

export function getPracticeDomain(
  layer: 'cheatsheets' | 'interview',
  domainSlug: string,
): PracticeDomainGroup | undefined {
  return getPracticeLayer(layer)?.domains?.find((d) => d.slug === domainSlug.toLowerCase());
}

export function readIrSource(relativePath: string): string {
  return fs.readFileSync(path.join(getIrRoot(), relativePath), 'utf8');
}

export function getAdjacentPractice(
  href: string,
  siblings: PracticeArtifact[],
): { prev?: PracticeArtifact; next?: PracticeArtifact } {
  const idx = siblings.findIndex((a) => a.href === href);
  if (idx < 0) return {};
  return {
    prev: siblings[idx - 1],
    next: siblings[idx + 1],
  };
}

export function listLayerArtifacts(layer: PracticeLayer): PracticeArtifact[] {
  if (layer.artifacts) return layer.artifacts;
  return (layer.domains ?? []).flatMap((d) => d.artifacts);
}
