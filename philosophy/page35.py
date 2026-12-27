from pathlib import Path
from html import escape
import json
root = Path(__file__).resolve().parent
def render(number):
    c = next(x for x in map(json.loads,(root/'cards.jsonl').read_text().splitlines()) if x['id']==f'OH-P{number}')
    html = '''<!doctype html><html lang="ru"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>TITLE</title>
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
        art = f'<svg viewBox="0 0 120 90" aria-hidden="true"><defs><g id="wing{lang}"><path fill="#ed934b" stroke="#293e43" stroke-width="3" d="M60 46Q27 -4 5 7Q2 44 31 49Q8 71 30 81Q49 86 60 46Z"/><path fill="#973f2b" d="M57 47Q19 37 15 18Q38 22 57 47M54 52Q34 75 29 66Q32 54 54 52"/></g></defs><use href="#wing{lang}"/><use href="#wing{lang}" transform="translate(120 0) scale(-1 1)"/><path d="M48 20Q62 23 60 62M60 39Q60 22 72 20" fill="none" stroke="#293e43" stroke-width="3"/></svg>' if number==35 else '<svg viewBox="0 0 120 90" aria-hidden="true"><path fill="#ed934b" stroke="#293e43" stroke-width="3" d="M5 64V38Q60 -12 115 38V64H96Q60 2 24 64Z"/><path d="M4 71Q18 62 32 71T60 71T88 71T116 71M20 82Q34 73 48 82T76 82T104 82" stroke="#358b90" fill="none" stroke-width="3"/><path d="M43 58L77 50L70 61L53 64Z" fill="#964222"/></svg>'
        if number==37:
            art='<svg viewBox="0 0 120 90" aria-hidden="true"><ellipse cx="60" cy="63" rx="57" ry="18" fill="#97d6d2"/><path d="M17 56Q23 15 55 15T103 54Q82 76 17 56Z" fill="#b37350" stroke="#293e43" stroke-width="3"/><ellipse cx="58" cy="29" rx="28" ry="9" fill="#97d6d2" stroke="#293e43" stroke-width="2"/><path d="M43 29l13 -3M24 70q32 10 69 1" stroke="white" fill="none" stroke-width="3"/></svg>'
        html+=f'''<article lang="{lang}" id="{lang}"><nav><a href="https://github.com/pklimenkov/open-horizon/blob/main/philosophy/DIALOGUES.{lang}.md">Open Horizon · {c["id"]}</a><a href="{'#en' if ru else '#ru'}">{'English' if ru else 'Русский'}</a></nav>
{art}
<h1>{escape(d['title'])}</h1>'''
        for k,l in zip(['proposal','challenge','working_view','question'],labels):
            html+=f'<h2>{l}</h2><p>{escape(d[k])}</p>'
        html+=f'''<footer><a href="../sand/">{'Песочница' if ru else 'Sandbox'}</a><a href="../sand/volume.html">{'Остров 3D' if ru else '3D island'}</a><a href="../">{'Театр' if ru else 'Theatre'}</a><span>{'Павел и Сол' if ru else 'Pavel & Sol'} · 27.12.2026</span></footer></article>'''
    out=root.parent/'docs'/str(number)
    out.mkdir(exist_ok=True)
    (out/'index.html').write_text(html.replace('TITLE',escape(c['ru']['title'])+' · '+c['id'])+'</html>\n')

for number in (35,36,37):
    render(number)
