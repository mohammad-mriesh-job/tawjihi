import { useEffect, useState } from 'react';
import { Link as RouterLink } from 'react-router-dom';
import Box from '@mui/material/Box';
import Button from '@mui/material/Button';
import GlobalStyles from '@mui/material/GlobalStyles';
import Stack from '@mui/material/Stack';
import ToggleButton from '@mui/material/ToggleButton';
import ToggleButtonGroup from '@mui/material/ToggleButtonGroup';
import Typography from '@mui/material/Typography';
import MathText from '../components/MathText';
import { units } from '../data';
import type { RecallCard, RecallSheet } from '../data/types';
import { KIND, loadMarks, newCards, recall, tally } from '../lib/mapStore';

type Scope = 'sheets' | 'all' | 'forgotten' | 'new' | 's1' | 's2';

const print = {
  '@page': { size: 'A4', margin: '11mm' },
  '@media print': { 'body': { background: 'white !important' }, '.no-print': { display: 'none !important' } },
};

/** Two columns, the question and its answer: she covers the answer column with a sheet of paper and recalls it. */
function Group({ title, cards }: { title: string; cards: RecallCard[] }) {
  if (!cards.length) return null;
  return (
    <Box sx={{ mb: 2.5 }}>
      <Typography component="h2" sx={{ fontWeight: 800, fontSize: 16, bgcolor: '#e8eef6', px: 1, py: 0.25, breakAfter: 'avoid' }}>
        {title}
      </Typography>
      {cards.map((c) => (
        <Box
          key={c.id}
          sx={{ display: 'grid', gridTemplateColumns: '38% 1fr', columnGap: 1.5, borderBottom: '1px solid #c8cfda', py: 0.5, breakInside: 'avoid' }}
        >
          <MathText component="div" sx={{ fontSize: 12.5, fontWeight: 600, lineHeight: 1.75, minWidth: 0 }}>
            {c.front}
          </MathText>
          <Box sx={{ minWidth: 0, borderInlineStart: '1px dashed #9aa5b5', paddingInlineStart: '12px', '& .katex-display': { my: 0.25 } }}>
            <MathText component="div" sx={{ fontSize: 12.5, lineHeight: 1.75 }}>
              {c.back}
            </MathText>
            {[c.ex && `مثال: ${c.ex}`, c.note].filter(Boolean).map((t) => (
              <MathText key={t as string} component="div" sx={{ fontSize: 11.5, lineHeight: 1.7, color: '#374151' }}>
                {t as string}
              </MathText>
            ))}
          </Box>
        </Box>
      ))}
    </Box>
  );
}

/** One unit on one printed page: its lessons in two columns. */
function SheetPage({ sheet }: { sheet: RecallSheet }) {
  const unit = units.find((u) => u.number === sheet.unit);
  // the largest size that keeps the unit on one A4 page: units 3 and 5 are the long ones
  const rows = sheet.lessons.reduce((n, l) => n + l.rows.length, 0);
  const size = rows > 35 ? 11.5 : rows > 30 ? 12 : 13;
  return (
    <Box sx={{ mb: 4, '@media print': { mb: 0 }, '&:not(:first-of-type)': { breakBefore: 'page' } }}>
      <Typography component="h2" sx={{ fontWeight: 800, fontSize: 17 }}>
        الوحدة {sheet.unit}: {unit?.title}
      </Typography>
      <MathText component="div" sx={{ fontSize: 11.5, lineHeight: 1.7, border: '1px solid #9aa5b5', borderRadius: 1, px: 1, mb: 0.75 }}>
        {sheet.key}
      </MathText>
      <Box sx={{ columnCount: { xs: 1, sm: 2 }, columnGap: '14px', '@media print': { columnCount: 2 } }}>
        {sheet.lessons.map((l) => (
          <Box key={l.id} sx={{ mb: 1 }}>
            <Typography component="h3" sx={{ fontWeight: 800, fontSize: 13, bgcolor: '#e8eef6', px: 0.75, breakAfter: 'avoid' }}>
              {unit?.lessons.find((x) => x.id === l.id)?.title}
            </Typography>
            {l.rows.map((row) => (
              <Box key={row.label} sx={{ breakInside: 'avoid', borderBottom: '1px solid #dde2ea', py: 0.25 }}>
                <MathText sx={{ fontSize: size, lineHeight: 1.75, fontWeight: 800 }}>{`${row.label}: `}</MathText>
                <MathText sx={{ fontSize: size, lineHeight: 1.75 }}>{row.text}</MathText>
              </Box>
            ))}
          </Box>
        ))}
      </Box>
    </Box>
  );
}

export default function MapPrintPage() {
  const [marks] = useState(loadMarks);
  const [scope, setScope] = useState<Scope>('sheets');
  useEffect(() => {
    window.scrollTo(0, 0);
  }, []);
  const forgotten = tally([...recall.laws, ...recall.ideas, ...recall.mistakes], marks).forgotten;
  const pick = (cards: RecallCard[]) => 
    scope === 'forgotten' ? cards.filter((c) => marks[c.id] === 'forgotten') : scope === 'new' ? cards.filter((c) => c.new) : cards;
  const shown = units.filter((u) => (scope === 's1' ? u.semester === 1 : scope === 's2' ? u.semester === 2 : true));
  return (
    <Box sx={{ bgcolor: 'white', minHeight: '100vh', color: 'black' }}>
      <GlobalStyles styles={print} />
      <Stack
        className="no-print"
        direction={{ xs: 'column', sm: 'row' }}
        sx={{ gap: 1.5, p: 2, bgcolor: '#f4f6fa', borderBottom: '1px solid #e2e6ee', alignItems: { sm: 'center' }, flexWrap: 'wrap' }}
      >
        <ToggleButtonGroup exclusive size="small" value={scope} onChange={(_, v: Scope | null) => v && setScope(v)} sx={{ flexWrap: 'wrap', bgcolor: 'white' }}>
          <ToggleButton value="sheets">خلاصة الوحدات (7 صفحات)</ToggleButton>
          <ToggleButton value="all">كل البطاقات</ToggleButton>
          <ToggleButton value="s1">الوحدات 1–4</ToggleButton>
          <ToggleButton value="s2">الوحدات 5–7</ToggleButton>
          <ToggleButton value="new">الجديدة ({newCards.length})</ToggleButton>
          <ToggleButton value="forgotten" disabled={!forgotten}>
            ما نسيته ({forgotten})
          </ToggleButton>
        </ToggleButtonGroup>
        <Button variant="contained" onClick={() => window.print()}>
          اطبعي
        </Button>
        <Button component={RouterLink} to="/map">
          العودة إلى الخريطة
        </Button>
      </Stack>

      <Box sx={{ maxWidth: 820, mx: 'auto', p: { xs: 1.5, sm: 3 }, '@media print': { maxWidth: 'none', p: 0 } }}>
        {scope === 'sheets' ? (
          recall.sheets.map((s) => <SheetPage key={s.unit} sheet={s} />)
        ) : (
          <>
            <Typography component="h1" sx={{ fontWeight: 800, fontSize: 20 }}>
              خريطة المراجعة الأخيرة
            </Typography>
            <Typography sx={{ fontSize: 12.5, mb: 1.5 }}>غطّي عمود الجواب بورقة، واكتبي الجواب من ذاكرتك، ثم اكشفيه.</Typography>
          </>
        )}
        {scope !== 'sheets' && shown.map((u) => (
          <Box key={u.id}>
            <Group title={`الوحدة ${u.number} (${u.title}): ${KIND.laws.title}`} cards={pick(recall.laws.filter((c) => c.unit === u.number))} />
            <Group title={`الوحدة ${u.number}: إذا رأيتِ… ابدئي هكذا`} cards={pick(recall.ideas.filter((c) => c.unit === u.number))} />
          </Box>
        ))}
        {scope !== 's1' && scope !== 'sheets' && <Group title={KIND.mistakes.title} cards={pick(recall.mistakes)} />}
        {(scope === 'all' || scope === 's2') &&
          recall.exam.map((sec) => (
            <Box key={sec.title} sx={{ breakInside: 'avoid', mb: 1.5 }}>
              <Typography component="h2" sx={{ fontWeight: 800, fontSize: 15 }}>
                {sec.title}
              </Typography>
              {sec.items.map((it) => (
                <Typography key={it.text} sx={{ fontSize: 12.5, lineHeight: 1.8 }}>
                  • {it.label && <strong>{it.label}: </strong>}
                  {it.text}
                </Typography>
              ))}
            </Box>
          ))}
      </Box>
    </Box>
  );
}
