from pathlib import Path
from html import escape
import json
root = Path(__file__).resolve().parent
c = next(x for x in map(json.loads,(root/'cards.jsonl').read_text().splitlines()) if x['id']=='OH-P35')
html = '''<!doctype html><html lang="ru"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Жить как бабочка · OH-P35</title>
<style>
body{margin:0 auto;padding:32px 6vw 64px;max-width:710px;background:#fff9e9;color:#203e40;font:clamp(18px,2.4vw,22px)/1.52 Georgia,serif}
nav,footer{display:flex;justify-content:space-between;align-items:center;gap:15px;flex-wrap:wrap;font:600 15px/1.6 system-ui}
a{color:#17665f;text-underline-offset:4px}h1{font-size:clamp(38px,6vw,62px);line-height:1.04;letter-spacing:-.04em;margin:28px 0}
h2{font:700 14px system-ui;letter-spacing:.1em;text-transform:uppercase;color:#a74223;margin:28px 0 6px}
p{margin:0 0 20px}p:last-of-type{font-style:italic}footer{border-top:1px solid #d5c7a6;padding-top:20px;margin-top:30px}
#en{display:none}#en:target{display:block}#en:target~#ru{display:none}
svg{float:right;width:17%;margin:16px 0 0 10px;transform:rotate(15deg)}
</style>'''
for lang in ['en','ru']:
    d=c[lang]
    ru=lang=='ru'
    labels=['Предложение','Возражение','Рабочая позиция','Открытый вопрос'] if ru else ['Proposal','Challenge','Working view','Open question']
    html+=f'''<article lang="{lang}" id="{lang}"><nav><a href="https://github.com/pklimenkov/open-horizon/blob/main/philosophy/DIALOGUES.{lang}.md">Open Horizon · OH-P35</a><a href="{'#en' if ru else '#ru'}">{'English' if ru else 'Русский'}</a></nav>
<svg viewBox="0 0 120 90" aria-hidden="true"><defs><g id="wing{lang}"><path fill="#ed934b" stroke="#293e43" stroke-width="3" d="M60 46Q27 -4 5 7Q2 44 31 49Q8 71 30 81Q49 86 60 46Z"/><path fill="#973f2b" d="M57 47Q19 37 15 18Q38 22 57 47M54 52Q34 75 29 66Q32 54 54 52"/></g></defs><use href="#wing{lang}"/><use href="#wing{lang}" transform="translate(120 0) scale(-1 1)"/><path d="M48 20Q62 23 60 62M60 39Q60 22 72 20" fill="none" stroke="#293e43" stroke-width="3"/></svg>
<h1>{escape(d['title'])}</h1>'''
    for k,l in zip(['proposal','challenge','working_view','question'],labels):
        html+=f'<h2>{l}</h2><p>{escape(d[k])}</p>'
    html+=f'''<footer><a href="../sand/">{'Песочница' if ru else 'Sandbox'}</a><a href="../sand/volume.html">{'Остров 3D' if ru else '3D island'}</a><a href="../">{'Театр' if ru else 'Theatre'}</a><span>{'Павел и Сол' if ru else 'Pavel & Sol'} · 27.12.2026</span></footer></article>'''
(root.parent/'docs/35/index.html').write_text(html+'</html>\n')
