"""Helpers of the full-year mock papers (fy_p<k>_a.py = items 1-25, semester 1; fy_p<k>_b.py = items 26-50, semester 2).
Generic checks and figure drawers that the unit files define locally. The paper files take them from here: importing a
unit-exam or paper module would build that module's questions and render its figures into this folder."""
from qb import *
from u6_helpers import vt
import numpy as np

# only these names are exported: `from fy_helpers import *` must not re-export sympy's rem, roots, ... over the semester helpers
__all__ = ['num', 'ode_t_ok', 'shaded', 'bare', 'abs_fig', 'kx_fig', 'bare_area', 'vol_fig', 'pw_graph', 'bare_fill', 'loop_fig', 'named_line',
           'OptF', 'ray_end']


class OptF(O):
    """An option written through f(x), as 2023 #6 (f'(x) of sqrt(ln x) = 1/(2x f(x))): `f(x)` in the LaTeX stands for the
    expression fexpr of the stem, e.g. OptF(r'\\frac{1}{2x\\,f(x)}', 1/(2*x*fexpr), fexpr)."""

    def __init__(self, tex, val, fexpr, **kw):
        super().__init__(tex, val, **kw)
        self.fexpr = fexpr

    def parsed(self):
        return parse_tex(self.tex.replace('f(x)', r'\Phi '), {'Phi': self.fexpr})


def ray_end(v_, th_, len_):
    """end point (a complex number) of a drawn ray: from the vertex v_ at the angle th_, of length len_"""
    import cmath
    return v_ + len_*cmath.exp(1j*th_)


def num(expr):
    """numerical value of a definite integral (used for integrands with |...| or roots of negatives)"""
    return expr.evalf(40)


def ode_t_ok(Nt, rhs, t0, n0):
    """explicit solution N(t) of N' = rhs(t) with N(t0) = n0"""
    return same(diff(Nt, t) - rhs, 0) and same(Nt.subs(t, t0), n0)


def shaded(f_, lo, hi, xlim, ylim, ticks, label):
    """shaded area under f from lo to hi; only the x ticks given as {value: label} are shown (no y values,
    so the figure does not give the answer away)"""
    def draw(fig, ax):
        axes_style(ax, xlim, ylim, grid=False)
        xs = np.linspace(xlim[0], xlim[1], 400)
        ff = lambdify(x, f_, 'numpy')
        with np.errstate(all='ignore'):
            ys = ff(xs) + 0*xs
            ys[ys > ylim[1] + 1] = np.nan
            ax.plot(xs, ys, color='#1f5fbf', lw=1.8)
            xr = np.linspace(float(lo), float(hi), 200)
            ax.fill_between(xr, ff(xr) + 0*xr, 0*xr, color='#9cc3ef', alpha=0.85)
        ax.plot([float(hi)] * 2, [0, float(f_.subs(x, hi))], color='#444', lw=1)
        ax.set_xticks([float(v_) for v_ in ticks]); ax.set_xticklabels(list(ticks.values()))
        ax.set_yticks([])
        ax.text(*label, color='#1f5fbf')
    return draw


def bare(draw):
    """the same drawing with no numbers on the axes (only 0 at the origin), as the ministry draws areas and volumes:
    the limits come from the formulas"""
    def d(fig, ax):
        draw(fig, ax)
        ax.set_xticks([]); ax.set_yticks([])
        ax.annotate('$0$', xy=(0, 0), xytext=(-10, -12), textcoords='offset points', fontsize=10)
    return d


def abs_fig(c_, d_, xr, xlim, ylim, xt, yt, label):
    """2024 #4 drawing: the V-shaped graph of |x - c| + d on a grid (arrowheads on both arms), nothing shaded;
    the limits of the integral are only in the stem"""
    def draw(fig, ax):
        axes_style(ax, xlim, ylim, grid=True)
        ax.set_xticks(xt); ax.set_yticks(yt)
        xs = np.linspace(xr[0], xr[1], 401)
        ys = np.abs(xs - c_) + d_
        ax.plot(xs, ys, color='#1f5fbf', lw=2)
        for i_, j_ in ((6, 0), (-7, -1)):
            ax.annotate('', xy=(xs[j_], ys[j_]), xytext=(xs[i_], ys[i_]),
                        arrowprops=dict(arrowstyle='-|>', color='#1f5fbf', lw=1.4, mutation_scale=12))
        ax.text(*label, r'$f(x)$', color='#1f5fbf', fontsize=12)
    return draw


def kx_fig(f_, lo, hi, xlim, ylim, ticks, label):
    """2026r #6 drawing: a decreasing curve in the first quadrant (arrowheads at both ends), the region under it from
    x = lo to x = hi shaded, only the x marks in ticks ({value: label}) shown. hi is drawn schematically (labelled a),
    so the figure does not give the answer away."""
    def draw(fig, ax):
        axes_style(ax, xlim, ylim, grid=False)
        ff = lambdify(x, f_, 'numpy')
        x_top = float(solve(f_ - (ylim[1] - 0.4), x)[0])
        xs = np.linspace(x_top, xlim[1] - 0.25, 400)
        ax.plot(xs, ff(xs), color='#1f5fbf', lw=1.8)
        for i_, j_ in ((5, 0), (-6, -1)):
            ax.annotate('', xy=(xs[j_], ff(xs[j_])), xytext=(xs[i_], ff(xs[i_])),
                        arrowprops=dict(arrowstyle='-|>', color='#1f5fbf', lw=1.4, mutation_scale=12))
        xr = np.linspace(lo, hi, 200)
        ax.fill_between(xr, ff(xr), 0*xr, color='#9cc3ef', alpha=0.85)
        for x_ in (lo, hi):
            ax.plot([x_, x_], [0, float(ff(x_))], color='#444', lw=1)
        ax.set_xticks(list(ticks)); ax.set_xticklabels(list(ticks.values()))
        ax.set_yticks([])
        ax.text(*label, color='#1f5fbf', fontsize=12)
    return draw


def bare_area(curves, fills, xlim, ylim, labels=()):
    """area between curves drawn as the ministry draws it: no numbers on the axes except 0 at the origin (the limits
    come from the formulas). curves = [(f, colour)], fills = [(top, bottom, a, b)], labels = [(x, y, text, colour)]"""
    def draw(fig, ax):
        axes_style(ax, xlim, ylim, ticks=False)
        xs = np.linspace(xlim[0], xlim[1], 800)
        for f_, col in curves:
            ys = lambdify(x, f_, 'numpy')(xs) + 0*xs
            ys = np.where((ys > ylim[1] + 2) | (ys < ylim[0] - 2), np.nan, ys)
            ax.plot(xs, ys, color=col, lw=1.8)
        for top, bot, a_, b_ in fills:
            xr = np.linspace(float(a_), float(b_), 400)
            ax.fill_between(xr, lambdify(x, top, 'numpy')(xr) + 0*xr, lambdify(x, bot, 'numpy')(xr) + 0*xr,
                            color='#9cc3ef', alpha=0.85, lw=0)
        for tx_, ty_, s_, col in labels:
            ax.text(tx_, ty_, s_, color=col, fontsize=11)
        ax.text(-0.02*(xlim[1] - xlim[0]), -0.025*(ylim[1] - ylim[0]), '$0$', ha='right', va='top', fontsize=11)
    return draw


def vol_fig(f_, lo, hi, xend, xlim, ylim, line_label, f_label):
    """2026 #36 style: a curve leaving the x-axis at x = lo (not labelled), the full line x = hi with its label, the
    region between them shaded; only 0, the line and f(x) are labelled"""
    def draw(fig, ax):
        axes_style(ax, xlim, ylim, ticks=False)
        ff = lambdify(x, f_, 'numpy')
        xs = np.linspace(float(lo), xend, 300)
        ys = np.real(ff(xs + 0j))
        ax.plot(xs, ys, color='#1f5fbf', lw=1.8)
        ax.annotate('', xy=(xs[-1], ys[-1]), xytext=(xs[-12], ys[-12]),
                    arrowprops=dict(arrowstyle='-|>', color='#1f5fbf', lw=1.6))
        xr = np.linspace(float(lo), float(hi), 200)
        ax.fill_between(xr, np.real(ff(xr + 0j)), 0*xr, color='#9cc3ef', alpha=0.85, lw=0)
        h_ = float(hi)
        ax.annotate('', xy=(h_, ylim[1] - 0.1*(ylim[1] - ylim[0])), xytext=(h_, ylim[0] + 0.03*(ylim[1] - ylim[0])),
                    arrowprops=dict(arrowstyle='<->', color='#444', lw=1))
        ax.text(h_, ylim[1] - 0.07*(ylim[1] - ylim[0]), line_label, fontsize=11, ha='center', color='#444')
        ax.text(*f_label, r'$f(x)$', color='#1f5fbf', fontsize=11)
        ax.text(-0.02*(xlim[1] - xlim[0]), -0.025*(ylim[1] - ylim[0]), '$0$', ha='right', va='top', fontsize=11)
    return draw


def pw_graph(pts, xlim, ylim, xt, yt, label):
    """graph of a piecewise-linear f on a grid (old-curriculum style), axes x and y"""
    def draw(fig, ax):
        axes_style(ax, xlim, ylim, grid=True)
        ax.set_xticks(xt); ax.set_yticks(yt)
        tx_, vy_ = zip(*pts)
        ax.plot(tx_, vy_, color='#1f5fbf', lw=2)
        ax.text(*label, r'$f(x)$', color='#1f5fbf', fontsize=11)
    return draw


def bare_fill(curves, fill, xlim, ylim, labels=(), vlines=()):
    """area/volume figure drawn as the ministry draws it: no numbers on the axes except 0 at the origin, so the limits
    come from the formulas. curves = [(f, colour)], fill = (top, bottom, a, b) shaded between two expressions in x,
    labels = [(x, y, text, colour)], vlines = [(x0, label, label height)] full-height lines such as x = 3."""
    def draw(fig, ax):
        axes_style(ax, xlim, ylim, grid=False)
        xs = np.linspace(xlim[0], xlim[1], 800)
        with np.errstate(all='ignore'):
            for f_, col in curves:
                ys = np.asarray(lambdify(x, f_, 'numpy')(xs) + 0*xs, dtype=complex)
                ys = np.where(np.abs(ys.imag) < 1e-12, ys.real, np.nan)
                ys[(ys > ylim[1] + 2) | (ys < ylim[0] - 2)] = np.nan
                ax.plot(xs, ys, color=col, lw=1.8)
            top, bot, a_, b_ = fill
            xr = np.linspace(float(a_), float(b_), 400)
            yt = np.real(lambdify(x, top, 'numpy')(xr + 0j) + 0*xr)
            yb = np.real(lambdify(x, bot, 'numpy')(xr + 0j) + 0*xr)
            ax.fill_between(xr, yt, yb, color='#9cc3ef', alpha=0.85, lw=0)
        for x0, lab, ly in vlines:
            ax.annotate('', xy=(x0, ylim[1] - 0.04*(ylim[1] - ylim[0])), xytext=(x0, ylim[0] + 0.04*(ylim[1] - ylim[0])),
                        arrowprops=dict(arrowstyle='<->', color='#444', lw=1))
            ax.text(x0 + 0.03*(xlim[1] - xlim[0]), ly, lab, color='#444', fontsize=11)
        for (tx_, ty_, s_, col) in labels:
            ax.text(tx_, ty_, s_, color=col, fontsize=11)
        ax.set_xticks([]); ax.set_yticks([])
        ax.text(-0.02*(xlim[1] - xlim[0]), -0.03*(ylim[1] - ylim[0]), '$0$', ha='right', va='top', fontsize=11)
    return draw


def loop_fig(pts, arrows):
    """2023s #16 drawing: three arrows head to tail around a triangle, each labelled with its vector (no vertex
    letters, no coordinates). arrows: [(start, end, label, (dx, dy))] with start/end keys of pts."""
    def draw(fig, ax):
        ax.axis('off'); ax.set_aspect('equal')
        for s_, e_, lab, off in arrows:
            (x1, y1), (x2, y2) = pts[s_], pts[e_]
            ax.annotate('', xy=(x2, y2), xytext=(x1, y1),
                        arrowprops=dict(arrowstyle='-|>', color='#1f5fbf', lw=1.8, mutation_scale=18, shrinkA=0, shrinkB=0))
            ax.text((x1 + x2)/2 + off[0], (y1 + y2)/2 + off[1], lab, fontsize=15, color='#1f5fbf', ha='center', va='center')
        xs = [q_[0] for q_ in pts.values()]; ys = [q_[1] for q_ in pts.values()]
        ax.set_xlim(min(xs) - 0.9, max(xs) + 0.9); ax.set_ylim(min(ys) - 0.8, max(ys) + 0.5)
    return draw


def named_line(nm, p_, d_):
    """a line option r = p + t d written with its own vector name (the ministry names the four options r, m, n, p)"""
    return O(r'\vec{\mathbf{' + nm + r'}}=' + vt(*p_) + '+t' + vt(*d_), Tuple(Tuple(*p_), Tuple(*d_)), 'line')
