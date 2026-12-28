import { useEffect, useMemo, useRef, useState } from 'react';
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
import type { RecallCard } from '../data/types';
import { KIND, allCards, cardsWord, kindOf, loadMarks, recall, saveMarks, tally } from '../lib/mapStore';
import type { Mark, Marks } from '../lib/mapStore';

const KNOWN = '#2e7d32';
const FORGOTTEN = '#d97706';
const LEFT = '#d5dbe6';
/** first semester blue, second semester green, as on the home page */
const unitColor = (n: number) => (n <= 4 ? '#1d4e89' : '#0f766e');

type View = { part: 'laws' | 'ideas'; unit: number } | { part: 'mistakes' } | { part: 'exam' } | { part: 'forgotten' };

const cardsOf = (v: View, marks: Marks): RecallCard[] =>
  v.part === 'forgotten'
    ? allCards.filter((c) => marks[c.id] === 'forgotten')
    : v.part === 'mistakes'
      ? recall.mistakes
      : v.part === 'exam'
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
  /** the forgotten cards when she opened that list: a card she now knows stays in it until she leaves */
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
    () => (!view ? [] : view.part === 'forgotten' ? frozen : cardsOf(view, {})),
    [view, frozen],
  );

  const show = (v: View) => {
    setView(v);
    setOpen({});
    if (v.part === 'forgotten') setFrozen(cardsOf(v, marks));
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
        : view.part === 'mistakes'
          ? KIND.mistakes.title
          : `الوحدة ${view.unit}: ${KIND[view.part].title}`;
  const isOn = (v: View) => view !== null && sameView(view, v);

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
          اختاري مكانًا من الخريطة. في كل بطاقة اكتبي الجواب على ورقة أو قوليه بصوتٍ مسموع <strong>قبل</strong> أن تكشفيه،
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
              sx={{ display: 'grid', gap: 1, alignItems: 'stretch', gridTemplateColumns: { xs: '1fr 1fr', sm: '1.3fr 1fr 1fr' } }}
            >
              <Box sx={{ gridColumn: { xs: '1 / -1', sm: 'auto' }, display: 'flex', alignItems: 'center', gap: 1, pt: { xs: 0.75, sm: 0 } }}>
                <Box
                  sx={{ width: 30, height: 30, borderRadius: '50%', bgcolor: unitColor(u.number), color: 'white', display: 'grid', placeItems: 'center', fontWeight: 800, flexShrink: 0 }}
                >
                  {u.number}
                </Box>
                <Typography sx={{ fontWeight: 700 }}>{u.title}</Typography>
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
        <Stack spacing={1.5}>
          {cards.map((c, i) => (
            <MapCard
              key={c.id}
              card={c}
              n={i + 1}
              mark={marks[c.id]}
              open={!!open[c.id]}
              onToggle={() => setOpen((o) => ({ ...o, [c.id]: !o[c.id] }))}
              onMark={(m) => setMark(c.id, m)}
            />
          ))}
        </Stack>
        {view && (
          <Button sx={{ mt: 2 }} variant="outlined" onClick={() => topRef.current?.scrollIntoView({ behavior: 'smooth', block: 'start' })}>
            العودة إلى الخريطة
          </Button>
        )}
      </Box>
    </Stack>
  );
}
