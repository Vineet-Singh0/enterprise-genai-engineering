export interface IrFrontmatter {
  raw: Record<string, unknown>;
  title?: string;
  mode?: string;
  artifactType?: string;
  labId?: string;
  difficulty?: string;
  domains?: string[];
  summary?: string;
}

/** Minimal YAML-ish frontmatter parser for IR markdown (scalars + simple lists). */
export function parseFrontmatter(source: string): { data: IrFrontmatter; body: string } {
  const match = source.match(/^---\r?\n([\s\S]*?)\r?\n---\r?\n?([\s\S]*)$/);
  if (!match) {
    return { data: { raw: {} }, body: source };
  }

  const rawText = match[1];
  const body = match[2] ?? '';
  const raw: Record<string, unknown> = {};

  const lines = rawText.split(/\r?\n/);
  let i = 0;
  while (i < lines.length) {
    const line = lines[i];
    if (!line.trim() || line.trimStart().startsWith('#')) {
      i += 1;
      continue;
    }

    const kv = line.match(/^([A-Za-z0-9_]+):\s*(.*)$/);
    if (!kv) {
      i += 1;
      continue;
    }

    const key = kv[1];
    const rest = kv[2].trim();

    if (rest === '' || rest === '|' || rest === '>') {
      // Nested block or multiline — collect indented lines as string / skip structure
      const block: string[] = [];
      i += 1;
      while (i < lines.length && (/^\s+/.test(lines[i]) || lines[i].trim() === '')) {
        if (lines[i].trim()) block.push(lines[i].replace(/^\s+/, ''));
        i += 1;
      }
      if (block.every((b) => b.startsWith('- '))) {
        raw[key] = block.map((b) => stripScalar(b.slice(2)));
      } else if (block.length) {
        raw[key] = block.join('\n');
      } else {
        raw[key] = '';
      }
      continue;
    }

    if (rest.startsWith('[') && rest.endsWith(']')) {
      raw[key] = parseInlineList(rest);
      i += 1;
      continue;
    }

    raw[key] = stripScalar(rest);
    i += 1;
  }

  const domains = normalizeStringList(raw.domains);
  return {
    data: {
      raw,
      mode: typeof raw.mode === 'string' ? raw.mode : undefined,
      artifactType: typeof raw.artifact_type === 'string' ? raw.artifact_type : undefined,
      labId: typeof raw.lab_id === 'string' ? raw.lab_id : undefined,
      difficulty: typeof raw.difficulty === 'string' ? raw.difficulty : undefined,
      domains: domains.length ? domains : undefined,
      summary: typeof raw.summary === 'string' ? raw.summary : undefined,
    },
    body,
  };
}

function stripScalar(value: string): string {
  const v = value.trim();
  if ((v.startsWith('"') && v.endsWith('"')) || (v.startsWith("'") && v.endsWith("'"))) {
    return v.slice(1, -1);
  }
  if (v === 'true') return 'true';
  if (v === 'false') return 'false';
  if (v === 'null' || v === '~') return '';
  return v;
}

function parseInlineList(text: string): string[] {
  const inner = text.slice(1, -1).trim();
  if (!inner) return [];
  return inner.split(',').map((p) => stripScalar(p.trim())).filter(Boolean);
}

function normalizeStringList(value: unknown): string[] {
  if (Array.isArray(value)) return value.map(String);
  if (typeof value === 'string' && value) return [value];
  return [];
}

export function titleFromMarkdownBody(body: string, fallback: string): string {
  const match = body.match(/^#\s+(.+)$/m);
  if (match) return match[1].replace(/\s+/g, ' ').trim();
  return fallback;
}
