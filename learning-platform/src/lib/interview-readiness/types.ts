import type { DomainId } from '../curriculum/types';

export type PracticeLayerId =
  | 'cheatsheets'
  | 'interview'
  | 'labs'
  | 'system-design'
  | 'project-stories'
  | 'debugging';

export interface PracticeArtifact {
  id: string;
  title: string;
  slug: string;
  href: string;
  /** Absolute filesystem path */
  absPath: string;
  /** Path relative to interview-readiness/ */
  relativePath: string;
  layer: PracticeLayerId;
  mode?: string;
  artifactType?: string;
  domainId?: DomainId;
  domains?: string[];
  difficulty?: string;
  summary?: string;
}

export interface PracticeDomainGroup {
  id: DomainId;
  slug: string;
  name: string;
  href: string;
  artifacts: PracticeArtifact[];
}

export interface PracticeLayer {
  id: PracticeLayerId;
  title: string;
  mode: string;
  description: string;
  accent: string;
  href: string;
  /** Domain-scoped layers */
  domains?: PracticeDomainGroup[];
  /** Cross-domain curated packs */
  artifacts?: PracticeArtifact[];
}

export interface PracticeGraph {
  layers: PracticeLayer[];
  byHref: Record<string, PracticeArtifact>;
}

export const PRACTICE_LAYER_META: Record<
  PracticeLayerId,
  { title: string; mode: string; description: string; accent: string }
> = {
  // Hue-spread accents (cream UI): avoid teal↔cyan and gold↔rust collisions.
  cheatsheets: {
    title: 'Cheatsheets',
    mode: 'compress',
    description: 'Chapter compress sheets for fast interview recall.',
    accent: '#0d9488', // teal
  },
  interview: {
    title: 'Interview banks',
    mode: 'test',
    description: 'Chapter interview question sets (explain / trade-off / debug).',
    accent: '#ca8a04', // gold
  },
  labs: {
    title: 'Labs',
    mode: 'apply',
    description: 'Hands-on labs across RAG, agents, production, and enterprise.',
    accent: '#9333ea', // purple — out of green family (Compress teal / Narrate lime)
  },
  'system-design': {
    title: 'System design',
    mode: 'design',
    description: 'Timed GenAI and classic system-design interview packs.',
    accent: '#ea580c', // orange — away from Interview gold
  },
  'project-stories': {
    title: 'Project stories',
    mode: 'narrate',
    description: 'Behavioral-technical walkthroughs built from flagged labs.',
    accent: '#65a30d', // lime — away from Compress teal
  },
  debugging: {
    title: 'Debugging packs',
    mode: 'debug',
    description: 'Timed failure-localization drills with synthetic incidents.',
    accent: '#e11d48', // rose
  },
};

export function practiceModeAccent(modeOrLayer: string): string {
  const key = modeOrLayer.toLowerCase();
  const byLayer = (PRACTICE_LAYER_META as Record<string, { accent: string }>)[key];
  if (byLayer?.accent) return byLayer.accent;
  const byMode = Object.values(PRACTICE_LAYER_META).find((m) => m.mode === key);
  return byMode?.accent ?? '#1d4ed8';
}

/** User-facing labels (Home + Practice chrome). Keep IR mode ids internal. */
export const PRACTICE_UI_LABEL: Record<PracticeLayerId, string> = {
  cheatsheets: 'Recall',
  interview: 'Questions',
  labs: 'Hands-on',
  'system-design': 'Design',
  'project-stories': 'Stories',
  debugging: 'Debug',
};

export function practiceUiLabel(layer: PracticeLayerId): string {
  return PRACTICE_UI_LABEL[layer] ?? PRACTICE_LAYER_META[layer]?.mode ?? layer;
}

export const PRACTICE_DOMAIN_ORDER: DomainId[] = [
  'ENG',
  'AIF',
  'LLM',
  'RET',
  'AGT',
  'PROD',
  'ENT',
];
