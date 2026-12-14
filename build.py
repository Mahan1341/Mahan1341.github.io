"""Build the RU and EN pages with the Python standard library."""
from html import escape
from pathlib import Path
import json
import runpy

ROOT=Path(__file__).parent
OUT=ROOT/'docs'
PROJECTS=json.loads((ROOT/'projects.json').read_text(encoding='utf-8'))
SITE='https://mahan1341.github.io'
GH='https://github.com/Mahan1341'
CONTACTS=[('GitHub','Mahan1341',GH),('Telegram','@mahan1341','https://t.me/mahan1341'),
          ('Email','v.garanin@innopolis.university','mailto:v.garanin@innopolis.university')]
PR=[
    ('lints',1050,'Согласовал версии JUnit через BOM. После исправления прошли все 356 тестов LtByXslTest.|Aligned JUnit versions through the BOM. All 356 LtByXslTest cases then passed.'),
    ('eoc',1081,'Исправил передачу параметров командной строки в Maven и добавил регрессионный тест.|Fixed CLI argument handling in Maven and added a regression test.'),
    ('lints',1028,'Убрал устаревшее исключение из конфигурации SpotBugs.|Removed an obsolete exclusion from the SpotBugs configuration.'),
    ('lints',1029,'Упростил проверку ожидаемых дефектов в тестах на YAML.|Simplified assertions for expected defects in YAML-based tests.')]
GROUPS={'all':'Все проекты|All projects','ml':'Applied ML','cv':'Computer Vision','nlp':'NLP / LLM'}
ARROW='<span aria-hidden="true">↗</span>'
NEXT='<span aria-hidden="true">→</span>'
DOWN='<span aria-hidden="true">↓</span>'
BACK='<span aria-hidden="true">←</span>'

def at(lang, slug=''):
    return ('/en/' if lang=='en' else '/')+('projects/'+slug+'/' if slug else '')

def local(lang):
    def tr(s):
        return escape(s.split('|')[-1 if lang=='en' else 0],quote=True)
    return tr

def source(item):
    path=item['repo']
    return path if path.startswith('https:') else GH+'/'+path

def url(item,lang):
    return '/retail-spend-forecast/'+('?lang=en' if lang=='en' else '') if item['slug']=='retail' else at(lang,item['slug'])

def illustration(p):
    return f'<img src="/art/{p["slug"]}.svg" alt="" width="480" height="250">'

def render(lang,slug,title,summary,body):
    t=local(lang)
    home=at(lang)
    name=t('Владимир Гаранин|Vladimir Garanin')
    switch=''.join(f'<a href="{at(code,slug)}" hreflang="{code}" lang="{code}" data-language="{code}"'+(' aria-current="page"' if code==lang else '')+'>'+code.upper()+'</a>' for code in ('ru','en'))
    contact=''.join(f'<a href="{address}"><small>{kind}</small><span>{label} {ARROW}</span></a>' for kind,label,address in CONTACTS)
    path=at(lang,slug)
    doc=f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{summary}">
<meta name="theme-color" content="#f8f6ef">
<link rel="canonical" href="{SITE}{path}">
<link rel="alternate" hreflang="ru" href="{SITE}{at('ru',slug)}">
<link rel="alternate" hreflang="en" href="{SITE}{at('en',slug)}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{summary}">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:type" content="website">
<link rel="icon" href="/mark.svg" type="image/svg+xml">
<link rel="stylesheet" href="/style.css">
<script src="/app.js" defer></script>
</head>
<body id="top">
<a class="skip" href="#main">{t('К содержанию|Skip to content')}</a>
<div class="wrap">
<header>
<a class="brand" href="{home}"><span class="logo" aria-hidden="true">VG</span>{name if slug else t('Портфолио|Portfolio')}</a>
<nav aria-label="{t('Навигация|Navigation')}">
<a href="{home}#projects">{t('Проекты|Projects')}</a>
<a href="{home}#opensource">Open source</a>
<a href="#contact">{t('Контакты|Contact')}</a>
</nav>
<div class="languages" role="group" aria-label="{t('Язык|Language')}">{switch}</div>
</header>
<main id="main">
{body}
</main>
<footer id="contact">
<h2>{t('Контакты|Contact')}</h2>
<p>{t('Живу в Иннополисе. Могу работать удалённо или в гибридном формате до 40 часов в неделю.|I’m based in Innopolis and available for remote or hybrid work up to 40 hours a week.')}</p>
<div class="contact-grid">{contact}</div>
<div class="sign"><span>{name} &nbsp; / &nbsp; {t('Иннополис|Innopolis')}</span><a href="#top">{t('Наверх|Back to top')} ↑</a></div>
</footer>
</div>
</body></html>"""
    d=OUT/path.strip('/')
    d.mkdir(exist_ok=True,parents=True)
    (d/'index.html').write_text(doc+'\n',encoding='utf-8',newline='\n')

def front(lang):
    t=local(lang)
    name=t('Владимир Гаранин|Vladimir Garanin')
    slides=''
    for i,item in enumerate(PROJECTS[:3]):
        slides+=f"""
<a class="print" href="{url(item,lang)}" {'hidden' if i else ''}>
<div class="printline"><span>{t(GROUPS[item['group']])}</span><span>0{i+1} / 03</span></div>
{illustration(item)}
<div class="printtitle">{t(item['title'])} {ARROW}</div>
<div class="printnote">{t(item['stat'])} · {t(item['label'])}</div>
</a>"""
    filters=''
    for k,v in GROUPS.items():
        count=sum(1 for p in PROJECTS if k=='all' or p['group']==k)
        filters+=f'<button type="button" data-filter="{k}" aria-pressed="{str(k=="all").lower()}" aria-controls="catalog">{t(v)} <sup>{count}</sup></button>'
    grid=''
    for i,p in enumerate(PROJECTS):
        grid+=f"""
<article data-group="{p['group']}">
<a href="{url(p,lang)}">
<div class="art">{illustration(p)}</div>
<div class="info"><div class="overline">{t(GROUPS[p['group']])} &nbsp; / &nbsp; {p['year']}</div>
<h3>{t(p['title'])} {ARROW}</h3>
<p>{t(p['summary'])}</p></div></a></article>"""
    prs=''.join(f'<a class="pr" href="https://github.com/objectionary/{repo}/pull/{number}"><strong>{repo} #{number}</strong><span>{t(desc)}</span>{ARROW}</a>' for repo,number,desc in PR)
    desc=t('Учусь на третьем курсе Университета Иннополис. Ищу стажировку или работу младшим ML-инженером.|I’m a third-year student at Innopolis University looking for an internship or junior role in machine learning.')
    body=f"""
<section class="hero">
<div class="hello">
<div class="kicker">Machine Learning Engineer</div>
<h1>{name.split()[0]}<em>{name.split()[1]}</em></h1>
<p>{desc}</p>
<div class="actions"><a href="#projects" class="button">{t('Смотреть проекты|View projects')} {DOWN}</a><a href="{GH}" class="under">GitHub {ARROW}</a></div>
</div>
<div class="feature" role="region" aria-label="{t('Избранные проекты|Featured projects')}">
<span class="corners" aria-hidden="true">+<span>+</span></span>
<div class="stack" aria-live="polite">{slides}</div>
<div class="controls"><div class="dots" aria-hidden="true"><i class="lit"></i><i></i><i></i></div>
<button type="button" data-step="-1" aria-label="{t('Предыдущий проект|Previous project')}">{BACK}</button>
<button type="button" data-step="1" aria-label="{t('Следующий проект|Next project')}">{NEXT}</button></div>
</div>
</section>
<section class="section" id="projects">
<div class="toolbar"><h2>{t('Проекты|Projects')}</h2><div class="filters" role="group" aria-label="{t('Направление|Filter by field')}">{filters}</div></div>
<div class="grid" id="catalog">{grid}</div>
</section>
<section class="section contributions" id="opensource">
<div><div class="kicker">Open source</div><h2>Objectionary</h2><p>{t('В июле 2026 года разработчики lints и eoc приняли четыре моих PR.|The lints and eoc maintainers merged four of my pull requests in July 2026.')}</p></div>
<div class="changes">{prs}</div>
</section>"""
    render(lang,'',name+' · Machine Learning Engineer',desc,body)

def project(lang,p,i):
    t=local(lang)
    slug=p['slug']
    home=at(lang)
    nxt=PROJECTS[(i+1)%len(PROJECTS)]
    if isinstance(p['rows'][0],str):
        chart='<ol>'+''.join(f'<li>{t(row)}</li>' for row in p['rows'])+'</ol>'
    else:
        chart='<div class="bars">'+''.join(f'<div class="bar"><span>{t(label)}</span><div aria-hidden="true"><i style="width:{v*100:.3f}%"></i></div><b>{t(value)}</b></div>' for label,v,value in p['rows'])+'</div>'
    repo_text={'camera':'Отчёт и измерения|Report and measurements','sciaudit':'Отчёт на GitHub|Report on GitHub','ozon':'Условие на ODS|Task on ODS'}.get(slug,'Код на GitHub|Code on GitHub')
    action=t('О задаче|The task') if slug=='ozon' else t('Метод|Method')
    outcome=t('Отдельный проект на данных UCI|A separate study on UCI data') if slug=='ozon' else t('Результат|Findings')
    shortlink=f'<a href="{url(PROJECTS[2],lang)}" class="under">{t("Исследование UCI|UCI study")} {NEXT}</a>' if slug=='ozon' else ''
    body=f"""
<div class="trail"><a href="{home}#projects">{BACK} {t('Все проекты|All projects')}</a></div>
<section class="case">
<div><div class="kicker">{t(GROUPS[p['group']])} &nbsp;/&nbsp; {p['year']}</div>
<h1>{t(p['title'])}</h1>
<p>{t(p['intro'])}</p>
<div class="actions"><a class="button" href="{source(p)}">{t(repo_text)} {ARROW}</a></div></div>
<figure>{illustration(p)}<figcaption><strong>{t(p['stat'])}</strong><span>{t(p['label'])}</span></figcaption></figure>
</section>
<section class="section study">
<div><div class="kicker">{action}</div><h2>{t(p['heading'])}</h2><p>{t(p['first'])}</p><p>{t(p['second'])}</p></div>
<aside><h3>{t(p['caption'])}</h3>{chart}<div class="tech">{t(p['stack'])}</div></aside>
</section>
<section class="outcome"><div class="kicker">{outcome}</div><p>{t(p['takeaway'])}</p>{shortlink}</section>
<div class="following"><span>{t('Следующий проект|Next project')}</span><a href="{url(nxt,lang)}">{t(nxt['title'])} {NEXT}</a></div>"""
    render(lang,slug,t(p['title'])+' · '+t('Владимир Гаранин|Vladimir Garanin'),t(p['summary']),body)

if __name__=='__main__':
    runpy.run_path(str(ROOT/'illustrations.py'))
    for lang in ('ru','en'):
        front(lang)
        for i,p in enumerate(PROJECTS):
            if p['slug']!='retail':
                project(lang,p,i)
    (OUT/'.nojekyll').touch()
