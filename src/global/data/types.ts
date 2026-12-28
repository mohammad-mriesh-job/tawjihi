export type Difficulty = 'easy' | 'medium' | 'hard';

/**
 * Text fields support inline math between $...$ and display math between $$...$$ (KaTeX).
 */
/** Teaching-style worked solution shown when reviewing a question. */
export interface Explanation {
  /** how to recognise the method from the wording of the question */
  idea: string;
  /** numbered steps, each with its reason */
  steps: string[];
  /** a faster exam technique (substituting options, elimination), when one genuinely exists */
  quick?: string;
  /** why each option is wrong, indexed like `options` (null for the correct one) */
  wrong: (string | null)[];
  /** a warning or habit for the exam */
  tip?: string;
}

export interface Question {
  id: string;
  lesson: string;
  difficulty: Difficulty;
  text: string;
  options: [string, string, string, string];
  /** index of the correct option in `options` */
  answer: 0 | 1 | 2 | 3;
  solution: string;
  /** detailed explanation; when present it replaces `solution` in the review */
  explain?: Explanation;
  /** optional figure shown under the question text: "fig/<id>.svg" inside the unit's (or mock set's) folder */
  figure?: string;
}

export interface Lesson {
  id: string;
  title: string;
}

export interface Exam {
  id: string;
  title: string;
  questions: Question[];
}

export interface Unit {
  id: string;
  number: number;
  semester: 1 | 2;
  title: string;
  description: string;
  lessons: Lesson[];
  exams: Exam[];
}

export interface MockQuestion extends Question {
  /** skill group used in the results analysis */
  tag: string;
  /** finer question pattern shown in the review */
  pattern?: string;
  /** shared stem / note printed above this item (like the ministry paper) */
  lead?: string;
  /** number of consecutive items (starting here) that share the lead and stay on one page */
  group?: number;
}

export interface MockPaper {
  id: string;
  model: number;
  title: string;
  minutes: number;
  /** in the printed order: the lessons of each unit mixed, as in the ministry paper (since 2026-12-04) */
  questions: MockQuestion[];
  answerSpread: number[];
  /** for each printed item, its index in the generator files (lesson by lesson), the order printed until 2026-12-04 */
  sourceOrder: number[];
  /** number of items on each printed page, when the paper fixes its pages (the original ministry papers) */
  itemsPerPage?: number[];
  /** an original ministry paper, not a simulation: the exam it was set in and its date */
  official?: { session: string; date: string };
  /** a paper without the ministry's distribution of units: what the cover prints as its content */
  scope?: { units: string; note: string };
}

export interface MockSet {
  id: string;
  title: string;
  subtitle: string;
  exams: MockPaper[];
}

/** src/semesters/full-year: mock papers that cover both semesters in one paper. */
export interface FullYear {
  /** e.g. 'الفصلان الأول والثاني' */
  title: string;
  /** e.g. 'الوحدات من 1 إلى 7' */
  unitsLabel: string;
  mocks: MockSet;
  /** the original ministry papers (ministry-papers/) */
  ministry: MockSet;
}

/** One folder under src/semesters (semester-N/index.ts). */
export interface Semester {
  number: 1 | 2;
  /** short name, e.g. 'الفصل الأول' */
  title: string;
  /** e.g. 'الوحدات من 1 إلى 4' */
  unitsLabel: string;
  units: Unit[];
  /** full mock papers of this semester (mock-exams/) */
  mocks?: MockSet;
}
