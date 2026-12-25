import type { MockPaper, MockSet } from './types';
import { units } from './index';
import { fullYear, semesters } from '../../semesters';

/** the full-year set: 50 items in 3 hours, both semesters in one paper */
export const fullYearSet: MockSet = fullYear.mocks;

/** the original ministry papers, item by item as they were set */
export const ministrySet: MockSet = fullYear.ministry;

export const mockSets: MockSet[] = [...semesters.flatMap((s) => (s.mocks ? [s.mocks] : [])), fullYearSet, ministrySet];

export const setInfo: Record<string, { semester: string; units: string }> = Object.fromEntries([
  ...semesters.flatMap((s) => (s.mocks ? [[s.mocks.id, { semester: s.title, units: s.unitsLabel }]] : [])),
  ...[fullYearSet, ministrySet].map((set) => [set.id, { semester: fullYear.title, units: fullYear.unitsLabel }]),
]);

export function setOfPaper(id: string) {
  return mockSets.find((set) => set.exams.some((e) => e.id === id));
}

export function getPaper(id: string): MockPaper | undefined {
  for (const set of mockSets) {
    const p = set.exams.find((e) => e.id === id);
    if (p) return p;
  }
  return undefined;
}

export function unitOfLesson(lessonId: string) {
  return units.find((u) => u.lessons.some((l) => l.id === lessonId));
}
