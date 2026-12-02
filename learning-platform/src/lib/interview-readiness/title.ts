import { cleanDisplayTitle } from '../curriculum/slug';

export interface PracticeTitleParts {
  /** Short chapter / pack id when present (ENG-01, LAB-01, SD-01, …) */
  code?: string;
  /** Human title without layer prefix or code */
  label: string;
  /** Compact one-line label for sidebars / crumbs */
  short: string;
}

const LAYER_PREFIX =
  /^(Cheatsheet|Interview\s+Set|Interview\s+Bank|Lab|System\s+Design|Project\s+Story|Debugging(?:\s+Pack)?)\s*[—–:\-]\s*/i;

/**
 * UI-only title cleanup for Practice lists/sidebars.
 * Does not edit IR markdown sources.
 */
export function practiceTitleParts(rawTitle: string, artifactId?: string): PracticeTitleParts {
  let t = cleanDisplayTitle(rawTitle).replace(/\s+/g, ' ').trim();
  t = t.replace(LAYER_PREFIX, '').trim();

  // "Computer Science Fundamentals (ENG-01)" → pull trailing code
  let code: string | undefined;
  const trailing = t.match(/\(([A-Za-z]+-\d+)\)\s*$/);
  if (trailing) {
    code = trailing[1].toUpperCase();
    t = t.replace(/\s*\([A-Za-z]+-\d+\)\s*$/, '').trim();
  }

  // "ENG-01 Computer Science…" or "ENG-01 — Computer…"
  const leading = t.match(/^([A-Za-z]+-\d+)\s*[—–:\-]?\s*(.*)$/);
  if (leading) {
    code = code ?? leading[1].toUpperCase();
    t = leading[2].trim() || t;
  }

  // Fallback: artifact id like LAB-01 / SD-01 / eng/.../slug
  if (!code && artifactId) {
    const fromId = artifactId.match(/\b((?:LAB|SD|CSD|PS|DBG|[A-Z]{2,4})-\d+)\b/i);
    if (fromId) code = fromId[1].toUpperCase();
  }

  const label = t || cleanDisplayTitle(rawTitle);
  const short = code ? `${code} — ${label}` : label;
  return { code, label, short };
}

export function practiceListLabel(rawTitle: string, artifactId?: string): string {
  return practiceTitleParts(rawTitle, artifactId).short;
}

export function practiceSidebarLabel(rawTitle: string, artifactId?: string): string {
  const { code, label } = practiceTitleParts(rawTitle, artifactId);
  // Sidebar is narrow — prefer "ENG-01 · Computer Science Fundamentals"
  if (code) return `${code} · ${label}`;
  return label;
}
