import path from 'node:path';
import { fileURLToPath } from 'node:url';
import type { PracticeLayerId } from './types';

const __dirname = path.dirname(fileURLToPath(import.meta.url));

/** interview-readiness/ at repo root (learning-platform/src/lib/interview-readiness → ../../..) */
export function getIrRoot(): string {
  return path.resolve(__dirname, '../../../../interview-readiness');
}

export function getRepoRoot(): string {
  return path.resolve(__dirname, '../../../..');
}

export function practiceLayerHref(layer: PracticeLayerId): string {
  return `/practice/${layer}`;
}

export function practiceDomainHref(layer: 'cheatsheets' | 'interview', domainSlug: string): string {
  return `/practice/${layer}/${domainSlug}`;
}

export function practiceDocHref(
  layer: 'cheatsheets' | 'interview',
  domainSlug: string,
  slug: string,
): string {
  return `/practice/${layer}/${domainSlug}/${slug}`;
}

export function practicePackHref(
  layer: 'labs' | 'system-design' | 'project-stories' | 'debugging',
  idSlug: string,
): string {
  return `/practice/${layer}/${idSlug}`;
}
