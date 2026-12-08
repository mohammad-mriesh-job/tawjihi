import { raw } from './storage';
import { mockSets } from '../data/mocks';

export interface MockSession {
  startedAt: number;
  endsAt: number;
  answers: (number | null)[];
  answeredAt: (number | null)[];
  announced: number[];
  /** the answers follow the printed order (lessons mixed inside each unit since 2026-12-04); a session saved before
   *  holds them in the order the questions are written in and is carried over once by carryOverWrittenOrder */
  mixed?: true;
}
export interface MockResult {
  session: MockSession;
  finishedAt: number;
}
export interface MockAttempt {
  date: number;
  correct: number;
  total: number;
  seconds: number;
}

/** Papers whose questions were rewritten after publication. A saved session or result stores option indexes of the
 *  old questions, so those two keys get a revision suffix and old data is never applied to the new questions; the
 *  score history (attempts) is kept. */
const REVISION: Record<string, number> = {
  // 2026-10-15: semester-1 papers 6-10 rewritten; 2026-11-03: all ten semester-1 papers revised for variety
  's1-m1': 2, 's1-m2': 2, 's1-m3': 2, 's1-m4': 2, 's1-m5': 2,
  's1-m6': 3, 's1-m7': 3, 's1-m8': 3, 's1-m9': 3, 's1-m10': 3,
  // 2026-12-07: full-year papers 11-20 partly rewritten so that each paper brings ideas the papers before it did not ask
  // 2026-12-08: f13q50 and f22q49 read the normal table by the book's rule (the closest entry below), new options
  'fy-m11': 2, 'fy-m12': 2, 'fy-m13': 3, 'fy-m14': 2, 'fy-m15': 2,
  'fy-m16': 2, 'fy-m17': 2, 'fy-m18': 2, 'fy-m19': 2, 'fy-m20': 2,
  'fy-m22': 2,
};
const rev = (id: string) => (REVISION[id] ? `@${REVISION[id]}` : '');

export const mockKey = {
  session: (id: string) => `mock:session:${id}${rev(id)}`,
  result: (id: string) => `mock:result:${id}${rev(id)}`,
  attempts: (id: string) => `mock:attempts:${id}`,
};

export function mockAttempts(id: string): MockAttempt[] {
  return raw.get<MockAttempt[]>(mockKey.attempts(id)) ?? [];
}

/** Until 2026-12-04 every paper printed its items lesson by lesson; now the lessons of each unit are mixed, as in the
 *  ministry paper (the same questions with the same options). A session or result saved before stores its answers in
 *  the old order: at start-up each answer is moved, once, to its question's printed position. */
export function carryOverWrittenOrder() {
  for (const paper of mockSets.flatMap((set) => set.exams)) {
    const move = (s: MockSession): MockSession | null =>
      s.mixed || s.answers?.length !== paper.sourceOrder.length
        ? null
        : {
            ...s,
            mixed: true,
            answers: paper.sourceOrder.map((k) => s.answers[k] ?? null),
            answeredAt: paper.sourceOrder.map((k) => s.answeredAt?.[k] ?? null),
          };
    const session = raw.get<MockSession>(mockKey.session(paper.id));
    const s = session && move(session);
    if (s) raw.set(mockKey.session(paper.id), s);
    const result = raw.get<MockResult>(mockKey.result(paper.id));
    const r = result?.session && move(result.session);
    if (result && r) raw.set(mockKey.result(paper.id), { ...result, session: r });
  }
}
