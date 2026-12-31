"""Writing: a shelf of journals. Each one is an article of nine handwritten, upright pages, in English and French.

To add an article, put these in the repository:
  writing/<slug>.en.md and <slug>.fr.md      the text (title, standfirst, byline, paragraphs; sources are optional)
  writing/<slug>.json                        the cover colour and the nine pages: the first words of each page in both
                                             languages, the photograph's description, the paragraph it follows and
                                             who took it (real photographs only, never generated or staged ones)
  assets/writing/<slug>/cover.webp, 1.webp to 9.webp
William's rule: every article has nine pages. The build stops when an article has more or fewer."""
import glob, hashlib, html, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
PAGES = 9
HAND = "/assets/fonts/kalam.woff2"

def _v(rel):
    return rel + "?v=" + hashlib.sha1(open(os.path.join(HERE, rel.lstrip("/")), "rb").read()).hexdigest()[:8]

def _load(path):
    src = open(path, encoding="utf-8").read()
    meta, text = re.match(r"---\n(.*?)\n---\n(.*)", src, re.S).groups()
    meta = {k.strip(): v.strip().strip('"') for k, v in (l.split(":", 1) for l in meta.splitlines())}
    text, _, sources = text.strip().partition("\n## Sources\n")
    title, stand, byline, *paras = text.strip().split("\n\n")
    assert title == "# " + meta["title"] and stand == f"*{meta['standfirst']}*" and byline.startswith(meta["author"] + ", "), path + " opens differently than expected"
    return {"meta": meta, "paras": paras, "sources": [l[2:] for l in sources.strip().splitlines()]}

def _split(paras, starts, name):
    """The paragraphs of each page as (text, True when it continues the page before). A page starts where its first words stand."""
    whole = "\n\n".join(paras)
    at = [0]
    for s in starts[1:]:
        assert whole.count(s) == 1, f"{name}: the page start {s!r} must stand once in the text"
        at.append(whole.index(s))
    assert at == sorted(at) and len(at) == PAGES, f"{name}: an article has exactly {PAGES} pages, in order"
    out = []
    for a, b in zip(at, at[1:] + [len(whole)]):
        ps = whole[a:b].strip().split("\n\n")
        cont = a > 0 and whole[a - 2:a] != "\n\n"
        out.append([(p, cont and i == 0) for i, p in enumerate(ps)])
    assert " ".join(p for pg in out for p, _ in pg).split() == whole.split(), f"{name}: words were lost between pages"
    return out

def articles():
    """Newest first. The oldest is number 1."""
    out = []
    for f in glob.glob(os.path.join(HERE, "writing", "*.json")):
        slug = os.path.basename(f)[:-5]
        plan = json.load(open(f, encoding="utf-8"))
        assert len(plan["pages"]) == PAGES, f"{slug}: an article has exactly {PAGES} pages"
        a = {"slug": slug, **plan}
        for lang in ("en", "fr"):
            a[lang] = _load(f[:-5] + f".{lang}.md")
            a[lang]["pages"] = _split(a[lang]["paras"], [p.get(lang) for p in plan["pages"]], f"{slug}.{lang}")
        out.append(a)
    out.sort(key=lambda a: (a["en"]["meta"]["date"], a["slug"]))
    for i, a in enumerate(out): a["n"] = i + 1
    return out[::-1]

def paths():
    return ["/writing"] + [f"/writing/{a['slug']}" for a in articles()]

def curl(x):
    """English quotation marks and apostrophes."""
    x = re.sub(r'(^|[\s(\[])"', "\\1\u201c", x).replace('"', "\u201d")
    return x.replace("'", "\u2019")

def pages(typo, t, head, header, footer):
    FR = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre"]
    EN = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
    set_ = {"en": curl, "fr": typo}
    def line(x, lang):
        x = html.escape(set_[lang](x), quote=False)
        return re.sub(r"\[(.+?)\]\((https://[^)\s]+)\)", r'<a href="\2" target="_blank" rel="noopener">\1</a>', x)
    def two(a, key): return t(curl(a["en"]["meta"][key]), typo(a["fr"]["meta"][key]))
    def date(a, day=True):
        y, m, d = map(int, a["en"]["meta"]["date"].split("-"))
        return t(f"{EN[m - 1]} {d}, {y}", f"{d} {FR[m - 1]} {y}") if day else t(f"{EN[m - 1]} {y}", f"{FR[m - 1].capitalize()} {y}")
    def img(a, name, alts, lang="", extra=""):
        en, fr = (html.escape(x, quote=True) for x in (curl(alts[0]), typo(alts[1])))
        alt = f'alt="{fr if lang == "fr" else en}"' + ("" if lang else f' data-alt-fr="{fr}"')
        return f'<img src="{_v(f"/assets/writing/{a["slug"]}/{name}.webp")}" {alt}{extra}>'
    font = f'<link rel="preload" href="{HAND}" as="font" type="font/woff2" crossorigin>'
    css = font + f'<link rel="stylesheet" href="{_v("/assets/writing.css")}">'
    script = f'<script src="{_v("/assets/writing.js")}" defer></script>'

    def cover(a):
        return f"""<span class="cv" style="--cv:{a['color']}"><span class="cv-spine" aria-hidden="true"><i>William Foteping</i><i>{t('Journal', 'Journal')} {a['n']}</i></span>
<span class="cv-face"><span class="cv-mast">Journal</span><span class="cv-line"><i>William Foteping</i><i>{t(f'Number {a["n"]}', f'Numéro {a["n"]}')}</i><i>{date(a, False)}</i></span>
<span class="cv-photo">{img(a, 'cover', a['cover'])}</span>
<strong>{two(a, 'title')}</strong><span class="cv-in"><i>{t('The article', typo("L'article"))}</i><b>1</b>{'<i>Sources</i><b>' + str(PAGES) + '</b>' if a['en']['sources'] else ''}<i>{t('Cover photograph', 'Photo de couverture')}</i><b>{a['cover_credit']}</b></span></span></span>"""

    def journal(a):
        link = f'/writing/{a["slug"]}'
        return f"""<article class="jr"><a class="jr-book" href="{link}" aria-label="{html.escape(curl(a['en']['meta']['title']), quote=True)}">
<span class="jr-under" aria-hidden="true"><b>{two(a, 'title')}</b><span class="art-en">{line(a['en']['paras'][0], 'en')}</span><span class="art-fr">{line(a['fr']['paras'][0], 'fr')}</span></span>
{cover(a)}</a>
<div class="jr-text"><p class="jr-date">{date(a)}</p><h2><a href="{link}">{two(a, 'title')}</a></h2><p class="jr-stand">{two(a, 'standfirst')}</p><p class="cta-row"><a class="btn jr-open" href="{link}">{t('Open the journal', 'Ouvrir le journal')} &rarr;</a><span class="jr-min">{t(f'{PAGES} pages', f'{PAGES} pages')}</span></p></div></article>"""

    shelf = "".join(journal(a) for a in articles())
    yield "writing.html", (head("Writing", "Articles by William Foteping, in English and French.", "/writing", css + script) + header("writing")
        + f'<section class="wrap wr"><h1>{t("Writing", "Écrits")}</h1>{shelf}</section>' + footer())

    for a in articles():
        def sheet(i):
            plan = a["pages"][i]
            def text(lang):
                photo, out = f'<figure>{img(a, i + 1, plan["photo"], lang, " loading=\"lazy\"" if i else "")}<figcaption>{plan["credit"]}</figcaption></figure>', []
                for k, (p, cont) in enumerate(a[lang]["pages"][i]):
                    if k == plan["after"]: out.append(photo)
                    out.append(f'<p{" class=\"cont\"" if cont else ""}>{line(p, lang)}</p>')
                if photo not in out: out.append(photo)
                if i == PAGES - 1 and a[lang]["sources"]:
                    out.append("<section class=\"src\"><h2>Sources</h2><ul>" + "".join(f"<li>{line(s, lang)}</li>" for s in a[lang]["sources"]) + "</ul></section>")
                return f'<div class="art-{lang} hand" lang="{lang}">{"".join(out)}</div>'
            opening = f'<header class="hd"><h1>{two(a, "title")}</h1><p class="hs">{two(a, "standfirst")}</p><p class="hb">William Foteping, {date(a)}</p></header>' if i == 0 else ""
            return f'<section class="pg{" on" if i == 0 else ""}" id="page-{i + 1}" aria-label="Page {i + 1}">{opening}{text("en")}{text("fr")}<span class="no" aria-hidden="true">{i + 1}</span></section>'
        numbers = "".join(f'<a href="#page-{i + 1}"{" aria-current=\"page\"" if i == 0 else ""} aria-label="Page {i + 1}">{i + 1}</a>' for i in range(PAGES))
        subject = html.escape(a["en"]["meta"]["title"].replace("?", "%3F"), quote=True)
        yield f"writing/{a['slug']}.html", (head(a["en"]["meta"]["title"], a["en"]["meta"]["standfirst"], f"/writing/{a['slug']}", css + script) + header("writing") + f"""<article class="bk" id="journal" style="--cv:{a['color']}">
<div class="bk-top"><a class="bk-back" href="/writing">&larr; {t('Writing', 'Écrits')}</a><div class="bk-lang" role="group" aria-label="Language"><button class="lang" data-lang="en" aria-pressed="true">English</button><button class="lang" data-lang="fr" aria-pressed="false">Français</button></div></div>
<div class="bk-pages">{"".join(sheet(i) for i in range(PAGES))}</div>
<nav class="bk-nav" aria-label="Pages"><button type="button" class="turn prev" disabled><span aria-hidden="true">&larr;</span> {t('Back', 'Retour')}</button><div class="nums">{numbers}</div><button type="button" class="turn next">{t('Next', 'Suite')} <span aria-hidden="true">&rarr;</span></button></nav>
<div class="bk-end"><a class="btn" href="/contact" data-mail="re:{subject}">{t('Write to me', 'Écrivez-moi')}</a><a class="btn ghost" href="/finished-work">{t('See the finished work', 'Voir le travail fini')}</a></div>
</article>""" + footer())
