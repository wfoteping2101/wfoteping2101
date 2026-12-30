"""Writing: a shelf of journals, each one an article that opens in the reading room, in English and French.
An article is two files in writing/: <slug>.en.md and <slug>.fr.md, with a photograph in assets/writing/<slug>.webp."""
import glob, hashlib, html, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
ALT = {"who-answers-for-the-work": ("Pipes and wiring in an open wall, before it is closed", "Tuyaux et câbles dans un mur ouvert, avant qu'on le referme")}

def _v(rel):
    return rel + "?v=" + hashlib.sha1(open(os.path.join(HERE, rel.lstrip("/")), "rb").read()).hexdigest()[:8]

def _load(path):
    src = open(path, encoding="utf-8").read()
    meta, text = re.match(r"---\n(.*?)\n---\n(.*)", src, re.S).groups()
    meta = {k.strip(): v.strip().strip('"') for k, v in (l.split(":", 1) for l in meta.splitlines())}
    text, sources = text.strip().split("\n## Sources\n")
    return meta, text.strip().split("\n\n"), [l[2:] for l in sources.strip().splitlines()]

def articles():
    """Newest first. The oldest is N° 01."""
    out = []
    for f in glob.glob(os.path.join(HERE, "writing", "*.en.md")):
        slug = os.path.basename(f)[:-6]
        out.append({"slug": slug, "en": _load(f), "fr": _load(f[:-6] + ".fr.md")})
    out.sort(key=lambda a: (a["en"][0]["date"], a["slug"]))
    for i, a in enumerate(out): a["n"] = f"{i + 1:02d}"
    return out[::-1]

def paths():
    return ["/writing"] + [f"/writing/{a['slug']}" for a in articles()]

def curl(x):
    """English quotation marks and apostrophes."""
    x = re.sub(r'(^|[\s(\[])"', "\\1\u201c", x).replace('"', "\u201d")
    return x.replace("'", "\u2019")

def pages(typo, t, head, header, footer):
    MONTHS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre"]
    EN = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
    set_ = {"en": curl, "fr": typo}
    def line(x, lang):
        x = html.escape(set_[lang](x), quote=False)
        return re.sub(r"\[(.+?)\]\((https://[^)\s]+)\)", r'<a href="\2" target="_blank" rel="noopener">\1</a>', x)
    def two(a, key): return t(curl(a["en"][0][key]), typo(a["fr"][0][key]))
    def date(a):
        y, m, d = map(int, a["en"][0]["date"].split("-"))
        return t(f"{EN[m - 1]} {d}, {y}", f"{d} {MONTHS[m - 1]} {y}")
    def minutes(a): return max(1, round(sum(len(p.split()) for p in a["en"][1]) / 220))
    def photo(a, extra=""):
        en, fr = ALT[a["slug"]]
        return f'<img src="{_v("/assets/writing/" + a["slug"] + ".webp")}" alt="{html.escape(en, quote=True)}" width="1200" height="1600"{extra}>'
    css = f'<link rel="stylesheet" href="{_v("/assets/writing.css")}">'
    script = f'<script src="{_v("/assets/writing.js")}" defer></script>'

    def journal(a):
        link = f'/writing/{a["slug"]}'
        first = lambda lang: line(a[lang][1][0], lang)
        return f"""<article class="jr rv"><a class="jr-book" href="{link}" aria-label="{html.escape(curl(a['en'][0]['title']), quote=True)}">
<span class="jr-page" aria-hidden="true"><b>{two(a, 'title')}</b><span class="art-en">{first('en')}</span><span class="art-fr">{first('fr')}</span></span>
<span class="jr-cover">{photo(a)}<span class="jr-label"><span class="jr-n">{t('Journal', 'Journal')} N° {a['n']}</span><strong>{two(a, 'title')}</strong><span class="jr-by">William Foteping</span></span></span></a>
<div class="jr-text"><p class="jr-date">{date(a)}</p><h2><a href="{link}">{two(a, 'title')}</a></h2><p class="jr-stand">{two(a, 'standfirst')}</p><p class="cta-row"><a class="btn jr-open" href="{link}">{t('Open and read', 'Ouvrir et lire')} &rarr;</a><span class="jr-min">{t(f'{minutes(a)} minutes', f'{minutes(a)} minutes')}</span></p></div></article>"""

    shelf = "".join(journal(a) for a in articles())
    yield "writing.html", (head("Writing", "Articles by William Foteping, in English and French.", "/writing", css + script) + header("writing")
        + f'<section class="wrap wr"><h1 class="rv">{t("Writing", "Écrits")}</h1>{shelf}</section>' + footer())

    for a in articles():
        def text(lang):
            m, paras, sources = a[lang]
            title, stand, byline, *rest = paras
            assert title == "# " + m["title"] and stand == f"*{m['standfirst']}*" and byline.startswith("William Foteping, "), "the article opens differently than expected"
            return (f'<div class="art-{lang}" lang="{lang}"><div class="wr-text">' + "".join(f"<p>{line(p, lang)}</p>" for p in rest)
                    + f'</div><section class="wr-src"><h2>Sources</h2><ul>' + "".join(f"<li>{line(s, lang)}</li>" for s in sources) + "</ul></section></div>")
        yield f"writing/{a['slug']}.html", (head(a["en"][0]["title"], a["en"][0]["standfirst"], f"/writing/{a['slug']}", css) + header("writing") + f"""<article class="wr-sheet">
<header class="wr-head"><div><a class="wr-back" href="/writing">&larr; {t('Writing', 'Écrits')}</a>
<h1>{two(a, 'title')}</h1><p class="wr-stand">{two(a, 'standfirst')}</p><p class="wr-by">William Foteping, {date(a)}</p>
<div class="wr-lang" role="group" aria-label="Language"><button class="lang" data-lang="en" aria-pressed="true">English</button><button class="lang" data-lang="fr" aria-pressed="false">Français</button></div></div>
<figure>{photo(a)}</figure></header>
{text('en')}
{text('fr')}
<div class="wr-end"><a class="btn" href="/contact" data-mail="re:{html.escape(a['en'][0]['title'].replace('?', '%3F'), quote=True)}">{t('Write to me', 'Écrivez-moi')}</a><a class="btn ghost" href="/finished-work">{t('See the finished work', 'Voir le travail fini')}</a></div>
</article>""" + footer())
