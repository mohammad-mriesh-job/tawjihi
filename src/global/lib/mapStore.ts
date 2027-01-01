import { fullYear } from '../../semesters';
import type { RecallCard } from '../data/types';
import { raw } from './storage';

/** The student's own judgement of a card of the recall map after she tried to recall it. */
export type Mark = 'known' | 'forgotten';
export type Marks = Record<string, Mark>;

const KEY = 'map:marks';

export const recall = fullYear.recall;
export const allCards: RecallCard[] = [...recall.laws, ...recall.ideas, ...recall.mistakes];

const byId = new Map(allCards.map((c) => [c.id, c]));
/** The cards of one lesson of a unit sheet. */
export const cardsOfLesson = (ids: string[]) => ids.map((id) => byId.get(id)).filter((c): c is RecallCard => !!c);
export const newCards = allCards.filter((c) => c.new);

export const loadMarks = (): Marks => raw.get<Marks>(KEY) ?? {};
export const saveMarks = (marks: Marks) => raw.set(KEY, marks);

export function tally(cards: RecallCard[], marks: Marks) {
  const known = cards.filter((c) => marks[c.id] === 'known').length;
  const forgotten = cards.filter((c) => marks[c.id] === 'forgotten').length;
  return { known, forgotten, left: cards.length - known - forgotten, total: cards.length };
}

/** Arabic counting: 3–10 بطاقات, from 11 on بطاقة. */
export const cardsWord = (n: number) => (n > 10 ? 'بطاقة' : 'بطاقات');

/** The four parts of the map; exam management has no cards. */
export type CardKind = 'laws' | 'ideas' | 'mistakes';

export const KIND: Record<CardKind, { title: string; front: string; back: string; reveal: string }> = {
  laws: { title: 'القوانين', front: '', back: '', reveal: 'أظهري القانون' },
  ideas: { title: 'الأفكار الوزارية', front: 'إذا رأيتِ', back: 'ابدئي هكذا', reveal: 'أظهري البداية' },
  mistakes: { title: 'الأخطاء المتكررة', front: 'احذري عند', back: 'افحصي', reveal: 'أظهري الفحص' },
};

export const kindOf = (c: RecallCard): CardKind => (c.id[0] === 'l' ? 'laws' : c.id[0] === 'i' ? 'ideas' : 'mistakes');
