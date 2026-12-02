import fs from 'node:fs';
import path from 'node:path';
import { parse as parseYaml } from 'yaml';
import { getIrRoot, getRepoRoot } from './paths';

export interface CuratedMapEntry {
  id: string;
  title: string;
  path: string;
  /** Absolute path to pack README.md when present */
  readmeAbsPath: string;
  status?: string;
  difficulty?: string;
  domains?: string[];
  track?: string;
}

type YamlMap = Record<string, unknown>;

/**
 * Load curated IR manifest maps with the `yaml` package for map fidelity.
 */
export function loadCuratedMap(
  mapFileName: string,
  idKeys: string[],
  listKeys: string[],
): CuratedMapEntry[] {
  const mapPath = path.join(getIrRoot(), 'manifest', mapFileName);
  if (!fs.existsSync(mapPath)) return [];

  const doc = parseYaml(fs.readFileSync(mapPath, 'utf8')) as YamlMap | null;
  if (!doc || typeof doc !== 'object') return [];

  const entries: CuratedMapEntry[] = [];
  const seen = new Set<string>();

  for (const listKey of listKeys) {
    const list = doc[listKey];
    if (!Array.isArray(list)) continue;

    for (const raw of list) {
      if (!raw || typeof raw !== 'object') continue;
      const item = raw as YamlMap;
      const id = firstString(item, idKeys);
      const relPath = firstString(item, ['path', 'seed_path']);
      if (!id || !relPath) continue;
      if (seen.has(id)) continue;

      const status = firstString(item, ['status']);
      if (status && /^deferred$/i.test(status)) continue;

      const absDir = resolveMapPath(relPath);
      const readmeAbsPath = resolveReadme(absDir);
      if (!readmeAbsPath) continue;

      seen.add(id);
      const domains = Array.isArray(item.domains)
        ? item.domains.map(String)
        : undefined;

      entries.push({
        id,
        title: firstString(item, ['title']) || id,
        path: relPath.replace(/\\/g, '/'),
        readmeAbsPath,
        status,
        difficulty: firstString(item, ['difficulty']),
        domains,
        track: firstString(item, ['track']) || listKey,
      });
    }
  }

  return entries;
}

function firstString(item: YamlMap, keys: string[]): string | undefined {
  for (const key of keys) {
    const value = item[key];
    if (typeof value === 'string' && value.trim()) return value.trim();
  }
  return undefined;
}

function resolveMapPath(relPath: string): string {
  const cleaned = relPath.replace(/\\/g, '/').replace(/\/$/, '');
  const repoRoot = getRepoRoot();
  const irRoot = getIrRoot();

  if (cleaned.startsWith('interview-readiness/')) {
    return path.join(repoRoot, cleaned);
  }
  if (path.isAbsolute(cleaned)) return cleaned;
  return path.join(irRoot, cleaned.replace(/^interview-readiness\//, ''));
}

function resolveReadme(absDir: string): string | null {
  if (!fs.existsSync(absDir)) return null;
  if (fs.statSync(absDir).isFile()) return absDir;
  const names = fs.readdirSync(absDir);
  const readme = names.find((n) => /^readme\.md$/i.test(n));
  return readme ? path.join(absDir, readme) : null;
}
