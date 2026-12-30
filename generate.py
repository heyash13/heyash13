"""Builds the animated profile graphics. Edit the data below, then run: python generate.py"""
import base64, os

DONE, PRIVATE, OPEN = 6, 8, 4
PROJECTS = 12
BY = "11 vulnerability reports, 6 pull requests, 1 proposal"
# file, logo, name, status text, state
CHIPS = [
    ("joserfc", "authlib", "joserfc", "2 fixed", "done"),
    ("jwcrypto", "latchset", "jwcrypto", "Fix merged", "done"),
    ("baremetal", "quanliew28", "baremetal.llm", "3 PRs merged", "done"),
    ("pyrit", "microsoft", "PyRIT", "Proposal open", "open"),
    ("mcp-scanner", "cisco-ai-defense", "mcp-scanner", "PR open", "open"),
    ("selfoss", "fossar", "selfoss", "PR open", "open"),
    ("shiori", "go-shiori", "Shiori", "PR open", "open"),
    ("private", None, None, "8 in review", "private"),
]
THEMES = {
    "dark": dict(bg="#0d1117", card="#161b22", line="#30363d", fg="#f0f6fc", mut="#9198a1", done="#00a888", private="#338ced", open="#e76624"),
    "light": dict(bg="#ffffff", card="#f6f8fa", line="#d1d9e0", fg="#1f2328", mut="#59636e", done="#00b894", private="#257de0", open="#f47230"),
}
FONT = 'text{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Helvetica,Arial,sans-serif}'
TOTAL = DONE + PRIVATE + OPEN
STATES = ["done"] * DONE + ["private"] * PRIVATE + ["open"] * OPEN


def svg(w, h, title, css, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-labelledby="t">'
            f'<title id="t">{title}</title><style>{FONT}@media (prefers-reduced-motion:no-preference){{{css}}}</style>{body}</svg>\n')


def summary(c, mobile):
    w, p, cols = (420, 20, 9) if mobile else (840, 28, 18)
    gap, th = 7, 34
    tw = (w - 2 * p - gap * (cols - 1)) / cols
    top = 80 if mobile else 60
    rows = TOTAL // cols
    ly = top + rows * (th + gap) + 30
    h = ly + 40
    css = """
.t{animation:drop .55s cubic-bezier(.2,1.3,.4,1) both}
.w{animation:wave 7s ease-in-out infinite}
.k{stroke-dasharray:22;animation:draw .5s ease-out both}
.r{animation:redact 3.5s ease-in-out infinite}
.o{transform-box:fill-box;transform-origin:center;animation:ping 2.4s ease-out infinite}
.n{animation:roll 1.1s cubic-bezier(.2,.8,.2,1) both}
@keyframes drop{from{opacity:0;transform:translateY(-22px)}}
@keyframes wave{0%,12%,100%{transform:none}6%{transform:translateY(-6px)}}
@keyframes draw{from{stroke-dashoffset:22}}
@keyframes redact{0%,100%{transform:scaleX(1)}50%{transform:scaleX(.45)}}
@keyframes ping{0%{transform:scale(1);opacity:.9}70%,100%{transform:scale(3);opacity:0}}
@keyframes roll{from{transform:translateY(var(--from))}}"""
    s = [f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="10" fill="{c["bg"]}" stroke="{c["line"]}"/>',
         f'<text x="{p}" y="38" font-size="20" font-weight="600" fill="{c["fg"]}">{TOTAL} contributions to {PROJECTS} projects</text>']
    s.append(f'<text x="{p}" y="62" font-size="15" fill="{c["mut"]}">{BY}</text>' if mobile else
             f'<text x="{w-p}" y="38" font-size="16" text-anchor="end" fill="{c["mut"]}">{BY}</text>')
    for i, st in enumerate(STATES):
        x, y = p + (i % cols) * (tw + gap), top + (i // cols) * (th + gap)
        cx, cy = x + tw / 2, y + th / 2
        d = i * .05
        s.append(f'<g class="t" style="animation-delay:{d:.2f}s"><g class="w" style="animation-delay:{2 + i * .09:.2f}s">'
                 f'<rect x="{x:.1f}" y="{y}" width="{tw:.1f}" height="{th}" rx="6" fill="{c[st]}"/>')
        if st == "done":
            s.append(f'<path class="k" style="animation-delay:{d + .5:.2f}s" d="M{cx-7:.1f} {cy+.5}l5 5l9 -10" fill="none" stroke="#fff" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>')
        elif st == "private":
            for j, k in enumerate((.62, .4)):
                s.append(f'<rect class="r" style="transform-origin:{x + 7:.1f}px 0;animation-delay:-{(i * .37 + j * .9) % 3.5:.2f}s" x="{x + 7:.1f}" y="{cy - 7 + j * 9}" width="{tw * k:.1f}" height="5" rx="1.5" fill="#fff" fill-opacity=".85"/>')
        else:
            s.append(f'<circle class="o" style="animation-delay:{i * .3:.1f}s" cx="{cx:.1f}" cy="{cy}" r="4" fill="#fff" opacity="0"/><circle cx="{cx:.1f}" cy="{cy}" r="4" fill="#fff"/>')
        s.append("</g></g>")
    for i, (label, n, st) in enumerate((("Merged or fixed", DONE, "done"), ("In private review", PRIVATE, "private"), ("Open in public", OPEN, "open"))):
        x = p + i * (w - 2 * p) / 3
        s.append(f'<rect x="{x:.1f}" y="{ly-18}" width="5" height="40" rx="2.5" fill="{c[st]}"/>'
                 f'<svg x="{x + 15:.1f}" y="{ly-24}" width="60" height="28"><g class="n" style="--from:{-n * 30}px;animation-delay:{.3 + i * .15:.2f}s">')
        s += [f'<text x="0" y="{24 + (n - v) * 30}" font-size="26" font-weight="700" fill="{c["fg"]}">{v}</text>' for v in range(n + 1)]
        s.append(f'</g></svg><text x="{x + 15:.1f}" y="{ly + 21}" font-size="{14 if mobile else 16}" fill="{c["mut"]}">{label}</text>')
    title = f"{TOTAL} contributions to {PROJECTS} projects: {DONE} merged or fixed, {PRIVATE} in private review, {OPEN} open in public"
    return svg(w, h, title, css, "".join(s))


def chip(c, mobile, i, logo, name, status, st):
    w, h = (142 if mobile else 164), 50
    per = 2 * (w - 2 + h - 2)
    css = f"""
.c{{animation:in .5s ease-out {.5 + i * .08:.2f}s both}}
.b{{stroke-dasharray:46 {per - 46};animation:beam 6s linear {i * -.75:.2f}s infinite}}
.p{{transform-box:fill-box;transform-origin:center;animation:ping 2.4s ease-out {i * .2:.1f}s infinite}}
.r{{animation:redact 3s ease-in-out infinite}}
@keyframes in{{from{{opacity:0;transform:translateY(8px)}}}}
@keyframes beam{{to{{stroke-dashoffset:{-per}}}}}
@keyframes ping{{0%{{transform:scale(1);opacity:.8}}70%,100%{{transform:scale(2.6);opacity:0}}}}
@keyframes redact{{0%,100%{{transform:scaleX(1)}}50%{{transform:scaleX(.55)}}}}"""
    box = f'x="1" y="1" width="{w-2}" height="{h-2}" rx="9"'
    s = [f'<g class="c"><rect {box} fill="{c["card"]}" stroke="{c["line"]}"/><rect class="b" {box} fill="none" stroke="{c[st]}" stroke-width="1.6" stroke-dasharray="0 {per}"/>']
    if logo:
        data = base64.b64encode(open(f"logos/{logo}.png", "rb").read()).decode()
        s.append(f'<clipPath id="q"><rect x="10" y="11" width="28" height="28" rx="6"/></clipPath><g clip-path="url(#q)"><rect x="10" y="11" width="28" height="28" fill="#fff"/><image x="10" y="11" width="28" height="28" href="data:image/png;base64,{data}"/></g>'
                 f'<text x="46" y="22" font-size="13.5" font-weight="600" fill="{c["fg"]}">{name}</text>')
    else:
        s.append(f'<rect x="10" y="11" width="28" height="28" rx="6" fill="{c["private"]}"/><path d="M19 24v-3a5 5 0 0 1 10 0v3M17.500 24h13v8.500h-13z" fill="none" stroke="#fff" stroke-width="2" stroke-linejoin="round"/>'
                 f'<rect class="r" style="transform-origin:46px 0" x="46" y="13" width="72" height="9" rx="2" fill="{c["mut"]}"/>')
    if st == "open":
        s.append(f'<circle class="p" cx="50" cy="34" r="3.5" fill="{c[st]}" opacity="0"/>')
    s.append(f'<circle cx="50" cy="34" r="3.5" fill="{c[st]}"/><text x="58" y="38" font-size="12" fill="{c["mut"]}">{status}</text></g>')
    return svg(w, h, f"{name or 'Private reports'}: {status}", css, "".join(s))


def write(path, text):
    with open(path, "w", encoding="utf8", newline="\n") as f:
        f.write(text)


os.makedirs("img", exist_ok=True)
for theme, c in THEMES.items():
    for mobile in (False, True):
        sfx = theme + ("-mobile" if mobile else "")
        write(f"img/tiles-{sfx}.svg", summary(c, mobile))
        for i, (file, *rest) in enumerate(CHIPS):
            write(f"img/{file}-{sfx}.svg", chip(c, mobile, i, *rest))
