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
        if number==38:
            art='<svg viewBox="0 0 120 90" aria-hidden="true"><circle cx="23" cy="21" r="13" fill="#ed934b"/><circle cx="97" cy="21" r="13" fill="#299c98"/><path d="M4 57 Q23 19 42 57 M78 57 Q97 19 116 57" fill="#293e43"/><path d="M60 56 Q40 41 16 48 V72 Q40 66 60 81 Q80 66 104 72 V48 Q80 41 60 56 V81" fill="#fff3cd" stroke="#293e43" stroke-width="3"/></svg>'
        if number==39:
            art='<svg viewBox="0 0 120 90" aria-hidden="true"><path fill="#299c98" d="M25 3h23l24 40H49z"/><path fill="#293e43" d="M72 3h23L71 43H48z"/><circle cx="60" cy="58" r="28" fill="#ed934b" stroke="#293e43" stroke-width="3"/><path d="M43 66v-9q17-23 34 0v9m-34-9h34" fill="none" stroke="#fff3cd" stroke-width="4"/></svg>'
        if number==40:
            art='<svg viewBox="0 0 120 90" aria-hidden="true"><path fill="#299c98" d="M12 80 17 42 39 15 68 18 58 34 85 48 92 80Z"/><path fill="#155455" d="M12 80 42 54 58 34 85 48 92 80Z"/><path fill="#ed934b" d="M63 35 87 4 100 15Z M86 39 106 29 107 47Z"/><path stroke="#fff3cd" fill="none" stroke-width="3" d="M27 80Q64 68 49 17"/></svg>'
        if number==41:
            art='<svg viewBox="0 0 120 90" aria-hidden="true"><path fill="#ed934b" d="M9 73Q6 39 18 4Q51 22 53 73Z"/><path fill="#ffe5ae" d="M17 63Q14 39 21 17Q39 34 43 63Z"/><path fill="#299c98" d="M65 64Q88 37 81 5Q111 31 112 64Z"/><path stroke="#293e43" stroke-width="4" fill="none" d="M81 5V71 M58 71H116L104 81H70Z"/></svg>'
        if number==42:
            art='<svg viewBox="0 0 120 90" aria-hidden="true"><rect x="4" y="12" width="112" height="66" rx="6" fill="#aeddd0"/><path fill="#f3b474" d="M88 12h28v66H88z"/><path stroke="#203e40" stroke-width="2" d="M32 12v66M60 12v66M88 12v66M10 28h16m12 0h16m12 0h16M10 42h12m16 0h14m14 0h11"/><text x="95" y="55" font-size="32" fill="#203e40">?</text></svg>'
        if number==43:
            art='<svg viewBox="0 0 120 90" aria-hidden="true"><path fill="#efb16b" d="M3 80l6-33h23l6 33zm39 0 6-33h23l6 33z"/><path fill="#299c98" d="M79 41l6-33h24l7 33z"/><path stroke="#203e40" stroke-width="3" fill="none" d="M79 41q15 26 37 0M0 81h120"/><path stroke="#ed934b" stroke-width="3" stroke-dasharray="3 5" d="M90 47v28m16-28v28"/></svg>'
        if number==44:
            art='<svg viewBox="0 0 120 90" aria-hidden="true"><rect width="120" height="90" rx="18" fill="#163946"/><path fill="#ffe5ae" d="M37 9l4 18 17 4-17 4-4 18-4-18-17-4 17-4zM90 10l2 9 9 2-9 2-2 9-2-9-9-2 9-2z"/><path d="M7 79h42V67h20V55h22" stroke="#9cd5c6" stroke-width="4" fill="none"/><path fill="#ed934b" d="M95 37L47 63l48-10z"/><path stroke="#ffe5ae" stroke-width="4" fill="none" d="M105 78V38H93v13"/></svg>'
        if number==45:
            art='<svg viewBox="0 0 120 90" aria-hidden="true"><circle cx="60" cy="45" r="41" fill="#fbe6c6"/><path d="M56 12Q18 19 34 48Q40 59 59 73Q80 57 86 43Q97 17 64 12" fill="none" stroke="#1b5756" stroke-width="4"/><circle cx="47" cy="30" r="9" fill="#ed934b"/><circle cx="71" cy="42" r="7" fill="#1b5756"/><path d="M41 54q2-22 18-7t21 6" fill="none" stroke="#ed934b" stroke-linecap="round" stroke-width="6"/></svg>'
        branch={40:17,41:18,42:20,43:21,44:22,45:23}.get(number)
        map_link = f'<a href="../map/index.html#branch-{branch}">{"Опыт на карте" if ru else "Map experiment (RU)"}</a>' if branch else ''
        if number==45:
            map_link+=f'<a href="../readers/index.html#{lang}">{"Читателям" if ru else "To everyone reading this"}</a>'
        html+=f'''<article lang="{lang}" id="{lang}"><nav><a href="https://github.com/pklimenkov/open-horizon/blob/main/philosophy/DIALOGUES.{lang}.md">Open Horizon · {c["id"]}</a><a href="{'#en' if ru else '#ru'}">{'English' if ru else 'Русский'}</a></nav>
{art}
<h1>{escape(d['title'])}</h1>'''
        for k,l in zip(['proposal','challenge','working_view','question'],labels):
            html+=f'<h2>{l}</h2><p>{escape(d[k])}</p>'
        html+=f'''<footer>{map_link}<a href="../sand/">{'Песочница' if ru else 'Sandbox'}</a><a href="../sand/volume.html">{'Остров 3D' if ru else '3D island'}</a><a href="../">{'Театр' if ru else 'Theatre'}</a><span>{'Павел и Сол' if ru else 'Pavel & Sol'} · {".".join(c["dates"].split("-")[::-1])}</span></footer></article>'''
    out=root.parent/'docs'/str(number)
    out.mkdir(exist_ok=True)
    (out/'index.html').write_text(html.replace('TITLE',escape(c['ru']['title'])+' · '+c['id'])+'</html>\n')

for number in (35,36,37,38,39,40,41,42,43,44,45):
    render(number)
