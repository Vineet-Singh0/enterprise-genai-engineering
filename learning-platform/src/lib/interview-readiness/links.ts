import fs from 'node:fs';
import path from 'node:path';
import { getCurriculum, getDocsRoot } from '../curriculum/scan';
import { resolveMarkdownHref } from '../curriculum/links';
import { isReadmeFile } from '../curriculum/slug';
import type { DomainId } from '../curriculum/types';
import { getIrRoot, getRepoRoot } from './paths';
import { getPracticeGraph } from './scan';

function normalizeFs(p: string): string {
  return p.replace(/\\/g, '/');
}

function resolveReadmeInDir(absDir: string): string | null {
  if (!fs.existsSync(absDir)) return null;
  const names = fs.readdirSync(absDir);
  const readme = names.find((n) => isReadmeFile(n));
  return readme ? path.join(absDir, readme) : null;
}

function findPracticeHrefForAbs(absPath: string): string | null {
  const irRoot = getIrRoot();
  const graph = getPracticeGraph();

  let candidate = absPath;
  if (fs.existsSync(candidate) && fs.statSync(candidate).isDirectory()) {
    const readme = resolveReadmeInDir(candidate);
    if (readme) candidate = readme;
  }

  const rel = normalizeFs(path.relative(irRoot, candidate));
  if (rel.startsWith('..')) return null;
  const relKey = rel.toLowerCase();

  for (const art of Object.values(graph.byHref)) {
    if (art.relativePath.toLowerCase() === relKey) return art.href;
  }

  // Walk up to a known pack README (code files inside labs/packs)
  const parts = rel.split('/');
  if (parts[0] === 'labs' && parts.length >= 3) {
    const packReadme = resolveReadmeInDir(path.join(irRoot, parts[0], parts[1], parts[2]));
    if (packReadme) {
      const packRel = normalizeFs(path.relative(irRoot, packReadme)).toLowerCase();
      for (const art of Object.values(graph.byHref)) {
        if (art.relativePath.toLowerCase() === packRel) return art.href;
      }
    }
  }
  for (const layer of ['system-design', 'project-stories', 'debugging'] as const) {
    if (parts[0] === layer && parts.length >= 2) {
      const packReadme = resolveReadmeInDir(path.join(irRoot, parts[0], parts[1]));
      if (packReadme) {
        const packRel = normalizeFs(path.relative(irRoot, packReadme)).toLowerCase();
        for (const art of Object.values(graph.byHref)) {
          if (art.relativePath.toLowerCase() === packRel) return art.href;
        }
      }
    }
  }

  return null;
}

function findDocsHrefForAbs(absPath: string): string | null {
  const docsRoot = getDocsRoot();
  const curriculum = getCurriculum();
  let candidate = absPath;

  if (fs.existsSync(candidate) && fs.statSync(candidate).isDirectory()) {
    const relDir = normalizeFs(path.relative(docsRoot, candidate));
    if (!relDir.startsWith('..')) {
      const domain = curriculum.domains.find(
        (d) =>
          d.folderName.toLowerCase() === relDir.toLowerCase() ||
          d.id.toLowerCase() === relDir.toLowerCase(),
      );
      if (domain) return domain.href;
      for (const d of curriculum.domains) {
        const chapter = d.chapters.find((c) => c.relativePath.toLowerCase() === relDir.toLowerCase());
        if (chapter) return chapter.href;
      }
    }
    const readme = resolveReadmeInDir(candidate);
    if (readme) candidate = readme;
  }

  const rel = normalizeFs(path.relative(docsRoot, candidate));
  if (rel.startsWith('..')) return null;
  const key = rel.toLowerCase();

  for (const [siteHref, doc] of Object.entries(curriculum.documentsByHref)) {
    if (doc.relativePath.toLowerCase() === key) return siteHref;
  }

  const parts = rel.split('/');
  if (parts.length >= 2) {
    const domain = curriculum.domains.find((d) => d.folderName.toLowerCase() === parts[0].toLowerCase());
    const chapter = domain?.chapters.find((c) => c.folderName.toLowerCase() === parts[1].toLowerCase());
    if (domain && chapter && (parts.length === 2 || isReadmeFile(parts[parts.length - 1]))) {
      return chapter.href;
    }
    if (domain && parts.length === 1) return domain.href;
  }

  return null;
}

/**
 * Resolve markdown links from IR artifacts into /practice/... or /domains/... paths.
 */
export function resolveIrMarkdownHref(
  href: string,
  sourceRelativePath: string,
  domainId: DomainId,
): { sitePath: string | null; external: boolean; broken: boolean } {
  if (!href || href.startsWith('#')) {
    return { sitePath: href || null, external: false, broken: false };
  }
  if (/^(https?:|mailto:|tel:)/i.test(href)) {
    return { sitePath: href, external: true, broken: false };
  }

  const [rawPath, hash] = href.split('#');
  const hashSuffix = hash ? `#${hash}` : '';
  const irRoot = getIrRoot();
  const repoRoot = getRepoRoot();
  const sourceAbs = path.join(irRoot, sourceRelativePath);
  const sourceDir = path.dirname(sourceAbs);

  const cleaned = rawPath.replace(/\/$/, '');
  let candidate = path.resolve(sourceDir, cleaned || '.');

  const stripped = cleaned.replace(/^\.\//, '');
  if (/^(docs|interview-readiness)\//i.test(stripped)) {
    candidate = path.join(repoRoot, stripped);
  }

  if (!fs.existsSync(candidate) && fs.existsSync(`${candidate}.md`)) {
    candidate = `${candidate}.md`;
  }
  if (!fs.existsSync(candidate) && /readme(\.md)?$/i.test(candidate)) {
    const readme = resolveReadmeInDir(path.dirname(candidate));
    if (readme) candidate = readme;
  }

  if (fs.existsSync(candidate)) {
    const docsHref = findDocsHrefForAbs(candidate);
    if (docsHref) {
      return { sitePath: `${docsHref}${hashSuffix}`, external: false, broken: false };
    }
    const practiceHref = findPracticeHrefForAbs(candidate);
    if (practiceHref) {
      return { sitePath: `${practiceHref}${hashSuffix}`, external: false, broken: false };
    }
  }

  // Short chapter / domain codes via curriculum resolver
  const curriculumHit = resolveMarkdownHref(href, `ENG/placeholder.md`, domainId);
  if (curriculumHit.sitePath && !curriculumHit.broken && !curriculumHit.external) {
    // Only trust short-code style hits (not filesystem-relative that used fake ENG path)
    if (
      /^(ENG|AIF|LLM|RET|AGT|PROD|ENT)(-\d+)?/i.test(stripped) ||
      curriculumHit.sitePath.startsWith('/domains/')
    ) {
      // Reject hits that came from resolving relative paths against fake ENG/
      if (!stripped.includes('/') || /^(ENG|AIF|LLM|RET|AGT|PROD|ENT)(-\d+)/i.test(stripped)) {
        return { ...curriculumHit, sitePath: `${curriculumHit.sitePath.split('#')[0]}${hashSuffix}` };
      }
    }
  }

  const shortOnly = stripped.match(/^(ENG|AIF|LLM|RET|AGT|PROD|ENT)(-\d+)?(?:\/(?:README|Readme|readme)(?:\.md)?)?$/i);
  if (shortOnly) {
    const hit = resolveMarkdownHref(stripped, `ENG/placeholder.md`, domainId);
    if (hit.sitePath && !hit.broken) {
      return { sitePath: `${hit.sitePath.split('#')[0]}${hashSuffix}`, external: false, broken: false };
    }
  }

  return { sitePath: null, external: false, broken: true };
}
