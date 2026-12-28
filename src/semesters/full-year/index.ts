import type { FullYear } from '../../global/data/types';
import mocks from './mock-exams/fy';
import ministry from './ministry-papers/ministry';
import recall from './recall-map/map';

/** The whole subject in one paper (both semesters), as the ministry paper since 2026. */
const fullYear: FullYear = {
  title: 'الفصلان الأول والثاني',
  unitsLabel: 'الوحدات من 1 إلى 7',
  mocks,
  ministry,
  recall,
};

export default fullYear;
