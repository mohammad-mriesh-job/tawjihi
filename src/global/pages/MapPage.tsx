import { Fragment, useEffect, useMemo, useRef, useState } from 'react';
import type { ReactNode } from 'react';
import { Link as RouterLink } from 'react-router-dom';
import Box from '@mui/material/Box';
import Breadcrumbs from '@mui/material/Breadcrumbs';
import Button from '@mui/material/Button';
import ButtonBase from '@mui/material/ButtonBase';
import Card from '@mui/material/Card';
import Chip from '@mui/material/Chip';
import Link from '@mui/material/Link';
import Paper from '@mui/material/Paper';
import Stack from '@mui/material/Stack';
import Typography from '@mui/material/Typography';
import CheckIcon from '@mui/icons-material/Check';
import ExpandMoreIcon from '@mui/icons-material/ExpandMore';
import PrintOutlinedIcon from '@mui/icons-material/PrintOutlined';
import ReplayIcon from '@mui/icons-material/Replay';
import MathText from '../components/MathText';
import { units } from '../data';
import type { RecallCard, RecallSheet } from '../data/types';
import { KIND, allCards, cardsOfLesson, cardsWord, kindOf, loadMarks, newCards, recall, saveMarks, tally } from '../lib/mapStore';
import type { Mark, Marks } from '../lib/mapStore';

const KNOWN = '#2e7d32';
const FORGOTTEN = '#d97706';
const LEFT = '#d5dbe6';
/** first semester blue, second semester green, as on the home page */
const unitColor = (n: number) => (n <= 4 ? '#1d4e89' : '#0f766e');

type View =
  | { part: 'sheet' | 'laws' | 'ideas'; unit: number }
  | { part: 'mistakes' }
  | { part: 'exam' }
  | { part: 'forgotten' }
  | { part: 'new' };

const cardsOf = (v: View, marks: Marks): RecallCard[] =>
  v.part === 'forgotten'
    ? allCards.filter((c) => marks[c.id] === 'forgotten')
    : v.part === 'new'
      ? newCards.filter((c) => marks[c.id] !== 'known').sort((a, b) => a.unit - b.unit)
      : v.part === 'mistakes'
        ? recall.mistakes
        : v.part === 'exam' || v.part === 'sheet'
          ? []
          : recall[v.part].filter((c) => c.unit === v.unit);

const sameView = (a: View, b: View) =>
  a.part === b.part && ('unit' in a ? a.unit : 0) === ('unit' in b ? b.unit : 0);

/** One place of the map: its name, a bar of her marks, and how many cards are left. */
function Place({ title, cards, marks, color, selected, onOpen }: {
  title: string;
  cards: RecallCard[];
  marks: Marks;
  color: string;
  selected: boolean;
  onOpen: () => void;
}) {
  const t = tally(cards, marks);
  return (
    <ButtonBase
      onClick={onOpen}
      aria-pressed={selected}
      sx={{
        display: 'block', width: '100%', textAlign: 'start', p: 1.25, borderRadius: 2, border: '2px solid',
        borderColor: selected ? color : '#e2e6ee', bgcolor: selected ? `${color}12` : 'white',
        '&:hover': { borderColor: color }, '&:focus-visible': { outline: `3px solid ${color}55` },
      }}
    >
      <Typography sx={{ fontWeight: 700, fontSize: { xs: 14, sm: 15 } }}>{title}</Typography>
      {cards.length > 0 && (
        <>
          <Box sx={{ display: 'flex', height: 8, borderRadius: 4, overflow: 'hidden', bgcolor: LEFT, my: 0.75 }}>
            <Box sx={{ width: `${(t.known / t.total) * 100}%`, bgcolor: KNOWN }} />
            <Box sx={{ width: `${(t.forgotten / t.total) * 100}%`, bgcolor: FORGOTTEN }} />
          </Box>
          <Typography variant="caption" color="text.secondary">
            {t.known === t.total ? 'اكتملت' : t.left === t.total ? `${t.total} ${cardsWord(t.total)}` : `بقي ${t.left} · نسيتِ ${t.forgotten}`}
          </Typography>
        </>
      )}
    </ButtonBase>
  );
}

function Labelled({ label, color, children }: { label: string; color: string; children: string }) {
  return (
    <Box>
      <Typography component="div" sx={{ fontWeight: 800, fontSize: 13, color, mb: 0.25 }}>
        {label}
      </Typography>
      <MathText component="div" sx={{ fontSize: 16 }}>
        {children}
      </MathText>
    </Box>
  );
}

function MapCard({ card, n, mark, open, onToggle, onMark }: {
  card: RecallCard;
  n: number;
  mark: Mark | undefined;
  open: boolean;
  onToggle: () => void;
  onMark: (m: Mark) => void;
}) {
  const kind = KIND[kindOf(card)];
  const side = mark === 'known' ? KNOWN : mark === 'forgotten' ? FORGOTTEN : LEFT;
  return (
    <Card sx={{ borderInlineStart: `6px solid ${side}` }}>
      <ButtonBase
        onClick={onToggle}
        aria-expanded={open}
        sx={{ display: 'flex', width: '100%', gap: 1.5, p: 2, textAlign: 'start', alignItems: 'flex-start', '&:focus-visible': { bgcolor: '#eef3fa' } }}
      >
        <Typography component="span" sx={{ fontWeight: 800, color: 'text.secondary', minWidth: 22, lineHeight: 2 }}>
          {n}
        </Typography>
        <Box sx={{ flexGrow: 1, minWidth: 0 }}>
          {kind.front && (
            <Typography component="div" sx={{ fontWeight: 800, fontSize: 13, color: 'secondary.dark' }}>
              {kind.front}:
            </Typography>
          )}
          <MathText component="div" sx={{ fontSize: 17, fontWeight: 600 }}>
            {card.front}
          </MathText>
          {card.new && <Chip size="small" label="جديدة" sx={{ height: 20, fontSize: 12, fontWeight: 700, bgcolor: '#e8eef6' }} />}
          {!open && (
            <Typography component="div" variant="body2" color="primary" sx={{ mt: 0.5, fontWeight: 700 }}>
              {kind.reveal}
              {mark && (
                <Box component="span" sx={{ color: side, mx: 1 }}>
                  · {mark === 'known' ? 'تعرفينها' : 'نسيتِها'}
                </Box>
              )}
            </Typography>
          )}
        </Box>
        <ExpandMoreIcon sx={{ color: 'text.secondary', mt: 0.5, transform: open ? 'rotate(180deg)' : 'none' }} />
      </ButtonBase>

      {open && (
        <Box sx={{ px: 2, pb: 2 }}>
          <Stack spacing={1.5} sx={{ p: { xs: 1.25, sm: 2 }, borderRadius: 2, bgcolor: '#f4f7fb', '& .katex-display': { my: 0.5, fontSize: { xs: 'min(17px, 3.2vw)', sm: '1em' } } }}>
            {kind.back ? (
              <Labelled label={kind.back} color={KNOWN}>{card.back}</Labelled>
            ) : (
              <MathText component="div" sx={{ fontSize: 17 }}>
                {card.back}
              </MathText>
            )}
            {card.ex && <Labelled label="مثال" color="#1d4e89">{card.ex}</Labelled>}
            {card.note && <Labelled label="انتبهي" color="#9a3412">{card.note}</Labelled>}
            {card.ref && (
              <Typography variant="body2" color="text.secondary">
                سُئلت في: {card.ref}
              </Typography>
            )}
          </Stack>
          <Stack direction="row" spacing={1} sx={{ mt: 1.5 }}>
            <Button
              fullWidth
              color="success"
              variant={mark === 'known' ? 'contained' : 'outlined'}
              startIcon={<CheckIcon />}
              onClick={() => onMark('known')}
            >
              أعرفها
            </Button>
            <Button
              fullWidth
              color="warning"
              variant={mark === 'forgotten' ? 'contained' : 'outlined'}
              startIcon={<ReplayIcon />}
              onClick={() => onMark('forgotten')}
            >
              نسيتها
            </Button>
          </Stack>
        </Box>
      )}
    </Card>
  );
}

/** One unit on one page, lesson by lesson. With the answers covered she recalls a line, then touches it to check. */
function UnitSheet({ sheet, color, renderCards }: { sheet: RecallSheet; color: string; renderCards: (cards: RecallCard[]) => ReactNode }) {
  const [covered, setCovered] = useState(false);
  const [shown, setShown] = useState<Record<string, boolean>>({});
  const [lesson, setLesson] = useState<string | null>(null);
  const lessons = units.find((u) => u.number === sheet.unit)?.lessons ?? [];
  return (
    <Stack spacing={2}>
      <Box sx={{ p: 2, borderRadius: 2, bgcolor: `${color}12`, border: `1px solid ${color}` }}>
        <Typography component="div" sx={{ fontWeight: 800, fontSize: 13, color }}>
          مفتاح الوحدة
        </Typography>
        <MathText component="div">{sheet.key}</MathText>
      </Box>
      <Button
        variant={covered ? 'contained' : 'outlined'}
        sx={{ alignSelf: 'flex-start' }}
        onClick={() => {
          setCovered(!covered);
          setShown({});
        }}
      >
        {covered ? 'أظهري الأجوبة كلها' : 'غطّي الأجوبة واختبري نفسك'}
      </Button>
      {sheet.lessons.map((l) => {
        const cards = cardsOfLesson(l.cards);
        const open = lesson === l.id;
        return (
          <Paper key={l.id} variant="outlined" sx={{ overflow: 'hidden', borderColor: color }}>
            <Typography component="h3" sx={{ fontWeight: 800, bgcolor: color, color: 'white', px: 2, py: 0.75 }}>
              {lessons.find((x) => x.id === l.id)?.title}
            </Typography>
            {l.rows.map((row) => {
              const key = l.id + row.label;
              const hidden = covered && !shown[key];
              return (
                <Box
                  key={key}
                  sx={{
                    display: 'grid', gridTemplateColumns: { xs: '1fr', sm: '30% 1fr' }, columnGap: 2, px: 2, py: 0.75,
                    borderTop: '1px solid #e2e6ee',
                  }}
                >
                  <MathText component="div" sx={{ fontWeight: 700, fontSize: 15, color }}>
                    {row.label}
                  </MathText>
                  {hidden ? (
                    <ButtonBase
                      onClick={() => setShown((s) => ({ ...s, [key]: true }))}
                      sx={{ justifyContent: 'flex-start', px: 1.5, py: 0.5, borderRadius: 1, bgcolor: '#eef1f6', fontSize: 14, fontWeight: 700, color: 'primary.main', fontFamily: 'inherit' }}
                    >
                      تذكّري ثم اكشفي
                    </ButtonBase>
                  ) : (
                    <MathText component="div" sx={{ fontSize: 16, minWidth: 0, overflowX: 'auto', overflowY: 'hidden' }}>
                      {row.text}
                    </MathText>
                  )}
                </Box>
              );
            })}
            <Box sx={{ px: 2, py: 1, borderTop: '1px solid #e2e6ee', bgcolor: '#fbfcfe' }}>
              <Button size="small" onClick={() => setLesson(open ? null : l.id)} aria-expanded={open}>
                {open ? 'أخفي بطاقات هذا الدرس' : `بطاقات هذا الدرس (${cards.length})`}
              </Button>
              {open && <Box sx={{ mt: 1 }}>{renderCards(cards)}</Box>}
            </Box>
          </Paper>
        );
      })}
    </Stack>
  );
}

function ExamManagement() {
  const colors = ['#1d4e89', '#e07a1f', '#2e7d32'];
  return (
    <Stack spacing={2}>
      {recall.exam.map((sec) => (
        <Paper key={sec.title} variant="outlined" sx={{ p: 2 }}>
          <Typography variant="h6" sx={{ mb: 1 }}>
            {sec.title}
          </Typography>
          {sec.clock && (
            <Box aria-hidden sx={{ display: 'flex', height: 14, borderRadius: 7, overflow: 'hidden', mb: 1.5 }}>
              {sec.items.map((it, i) => (
                <Box key={it.text} sx={{ flexGrow: parseInt(it.label ?? '0', 10), bgcolor: colors[i] }} />
              ))}
            </Box>
          )}
          <Stack spacing={1}>
            {sec.items.map((it, i) => (
              <Box key={it.text} sx={{ display: 'flex', gap: 1.25, alignItems: 'baseline' }}>
                {it.label ? (
                  <Typography sx={{ fontWeight: 800, color: colors[i], flexShrink: 0, minWidth: 82 }}>{it.label}</Typography>
                ) : (
                  <Box sx={{ width: 7, height: 7, borderRadius: '50%', bgcolor: 'primary.main', flexShrink: 0, transform: 'translateY(-2px)' }} />
                )}
                <Typography sx={{ lineHeight: 1.9 }}>{it.text}</Typography>
              </Box>
            ))}
          </Stack>
        </Paper>
      ))}
    </Stack>
  );
}

export default function MapPage() {
  const [marks, setMarks] = useState<Marks>(loadMarks);
  const [view, setView] = useState<View | null>(null);
  /** the forgotten (or new) cards when she opened that list: a card she now knows stays in it until she leaves */
  const [frozen, setFrozen] = useState<RecallCard[]>([]);
  const [open, setOpen] = useState<Record<string, boolean>>({});
  const topRef = useRef<HTMLDivElement>(null);
  const listRef = useRef<HTMLDivElement>(null);

  // the page opens at its top even when she came from the middle of another page
  useEffect(() => {
    window.scrollTo(0, 0);
  }, []);

  const all = tally(allCards, marks);
  const cards = useMemo(
    () => (!view ? [] : view.part === 'forgotten' || view.part === 'new' ? frozen : cardsOf(view, {})),
    [view, frozen],
  );

  const show = (v: View) => {
    setView(v);
    setOpen({});
    if (v.part === 'forgotten' || v.part === 'new') setFrozen(cardsOf(v, marks));
    requestAnimationFrame(() => listRef.current?.scrollIntoView({ behavior: 'smooth', block: 'start' }));
  };

  /** the same button again takes the mark away */
  const setMark = (id: string, m: Mark) => {
    const next = { ...marks };
    if (next[id] === m) delete next[id];
    else next[id] = m;
    setMarks(next);
    saveMarks(next);
    if (next[id] === 'known') setOpen((o) => ({ ...o, [id]: false }));
  };

  const title = !view
    ? ''
    : view.part === 'exam'
      ? 'إدارة الامتحان'
      : view.part === 'forgotten'
        ? 'ما نسيتِه'
        : view.part === 'new'
          ? 'البطاقات الجديدة'
          : view.part === 'mistakes'
            ? KIND.mistakes.title
            : view.part === 'sheet'
              ? `خلاصة الوحدة ${view.unit}: ${units.find((u) => u.number === view.unit)?.title}`
              : `الوحدة ${view.unit}: ${KIND[view.part].title}`;
  const isOn = (v: View) => view !== null && sameView(view, v);
  const newLeft = newCards.filter((c) => marks[c.id] !== 'known').length;
  const sheet = view?.part === 'sheet' ? recall.sheets.find((s) => s.unit === view.unit) : undefined;
  const mixed = view?.part === 'forgotten' || view?.part === 'new';

  /** cards one under the other; a list from several units gets a heading where the unit changes */
  const list = (cs: RecallCard[], headings = false) => (
    <Stack spacing={1.5}>
      {cs.map((c, i) => (
        <Fragment key={c.id}>
          {headings && (i === 0 || cs[i - 1].unit !== c.unit) && (
            <Typography sx={{ fontWeight: 800, color: c.unit ? unitColor(c.unit) : '#b45309', pt: 1 }}>
              {c.unit ? `الوحدة ${c.unit}: ${units.find((u) => u.number === c.unit)?.title}` : KIND.mistakes.title}
            </Typography>
          )}
          <MapCard
            card={c}
            n={i + 1}
            mark={marks[c.id]}
            open={!!open[c.id]}
            onToggle={() => setOpen((o) => ({ ...o, [c.id]: !o[c.id] }))}
            onMark={(m) => setMark(c.id, m)}
          />
        </Fragment>
      ))}
    </Stack>
  );

  return (
    <Stack spacing={3}>
      <Breadcrumbs>
        <Link component={RouterLink} to="/" underline="hover" color="inherit">
          الرئيسية
        </Link>
        <Typography color="text.primary">خريطة المراجعة</Typography>
      </Breadcrumbs>

      <Box>
        <Typography variant="h4" sx={{ fontSize: { xs: 26, md: 34 } }}>
          خريطة المراجعة الأخيرة
        </Typography>
        <Typography sx={{ mt: 1, maxWidth: 720, lineHeight: 1.9 }}>
          ابدئي بخلاصة الوحدة: كل دروسها في صفحة واحدة. ثم انتقلي إلى البطاقات، وفي كل بطاقة اكتبي الجواب على ورقة أو قوليه بصوتٍ مسموع <strong>قبل</strong> أن تكشفيه،
          ثم احكمي بصدق: «أعرفها» أو «نسيتها».
        </Typography>
        <Stack direction="row" sx={{ flexWrap: 'wrap', gap: 1, mt: 2 }}>
          <Chip label={`تعرفين ${all.known}`} sx={{ bgcolor: KNOWN, color: 'white', fontWeight: 700 }} />
          <Chip label={`نسيتِ ${all.forgotten}`} sx={{ bgcolor: '#b45309', color: 'white', fontWeight: 700 }} />
          <Chip label={`بقي ${all.left} من ${all.total}`} sx={{ fontWeight: 700 }} />
        </Stack>
        <Stack direction={{ xs: 'column', sm: 'row' }} spacing={1} sx={{ mt: 2 }}>
          <Button variant="contained" color="secondary" disabled={!all.forgotten} onClick={() => show({ part: 'forgotten' })}>
            اعرضي ما نسيته فقط
          </Button>
          <Button variant="contained" disabled={!newLeft} onClick={() => show({ part: 'new' })}>
            البطاقات الجديدة ({newLeft})
          </Button>
          <Button component={RouterLink} to="/map/print" variant="outlined" startIcon={<PrintOutlinedIcon />}>
            نسخة للطباعة
          </Button>
        </Stack>
      </Box>

      <Paper ref={topRef} variant="outlined" sx={{ p: { xs: 1.5, sm: 2.5 }, bgcolor: '#fbfcfe', scrollMarginTop: 80 }}>
        <Stack spacing={1.25}>
          {units.map((u) => (
            <Box
              key={u.id}
              sx={{ display: 'grid', gap: 1, alignItems: 'stretch', gridTemplateColumns: { xs: '1fr 1fr', sm: '1.3fr 0.8fr 1fr 1fr' } }}
            >
              <Box sx={{ gridColumn: { xs: '1 / -1', sm: 'auto' }, display: 'flex', alignItems: 'center', gap: 1, pt: { xs: 0.75, sm: 0 } }}>
                <Box
                  sx={{ width: 30, height: 30, borderRadius: '50%', bgcolor: unitColor(u.number), color: 'white', display: 'grid', placeItems: 'center', fontWeight: 800, flexShrink: 0 }}
                >
                  {u.number}
                </Box>
                <Typography sx={{ fontWeight: 700 }}>{u.title}</Typography>
              </Box>
              <Box sx={{ gridColumn: { xs: '1 / -1', sm: 'auto' }, display: 'grid' }}>
                <Place
                  title="خلاصة الوحدة"
                  cards={[]}
                  marks={marks}
                  color={unitColor(u.number)}
                  selected={isOn({ part: 'sheet', unit: u.number })}
                  onOpen={() => show({ part: 'sheet', unit: u.number })}
                />
              </Box>
              {(['laws', 'ideas'] as const).map((part) => (
                <Place
                  key={part}
                  title={KIND[part].title}
                  cards={cardsOf({ part, unit: u.number }, {})}
                  marks={marks}
                  color={unitColor(u.number)}
                  selected={isOn({ part, unit: u.number })}
                  onOpen={() => show({ part, unit: u.number })}
                />
              ))}
            </Box>
          ))}
          <Box sx={{ display: 'grid', gap: 1, gridTemplateColumns: '1fr 1fr', pt: 1, borderTop: '1px solid #e2e6ee' }}>
            <Place title={KIND.mistakes.title} cards={recall.mistakes} marks={marks} color="#b45309" selected={isOn({ part: 'mistakes' })} onOpen={() => show({ part: 'mistakes' })} />
            <Place title="إدارة الامتحان" cards={[]} marks={marks} color="#b45309" selected={isOn({ part: 'exam' })} onOpen={() => show({ part: 'exam' })} />
          </Box>
        </Stack>
      </Paper>

      <Box ref={listRef} sx={{ scrollMarginTop: 80 }}>
        {view && (
          <Typography variant="h5" sx={{ mb: 2 }}>
            {title}
          </Typography>
        )}
        {view?.part === 'exam' && <ExamManagement />}
        {sheet && (
          <UnitSheet
            key={sheet.unit}
            sheet={sheet}
            color={unitColor(sheet.unit)}
            renderCards={(cs) => list(cs)}
          />
        )}
        {list(cards, mixed)}
        {view && (
          <Button sx={{ mt: 2 }} variant="outlined" onClick={() => topRef.current?.scrollIntoView({ behavior: 'smooth', block: 'start' })}>
            العودة إلى الخريطة
          </Button>
        )}
      </Box>
    </Stack>
  );
}
