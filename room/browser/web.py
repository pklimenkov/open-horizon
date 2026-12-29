"""One chat per invocation. Browser never receives server credentials or room access."""
import asyncio
import json
import re
import sys
import os
from urllib.parse import urlsplit
from playwright.async_api import async_playwright,TimeoutError as BrowserTimeout

SITES={
    'GigaChat':('https://giga.chat/','textarea[placeholder="Спросите ГигаЧат"]'),
    'Alice':('https://alice.yandex.ru/','textarea'),
    'Kimi':('https://www.kimi.ai/','[contenteditable=true][role=textbox]'),
}

def blocked(text):
    if re.search(r"captcha|verify you are human|вы не робот|подтвердите, что вы|проверка безопасности|unusual traffic|security check|robot check",text,re.I):
        return 'challenge'
    if re.search(r"too many (people|requests)|limit reached|exceeded|лимит исчерпан|превышен лимит|слишком много запросов|попробуйте позже|temporarily unavailable",text,re.I):
        return 'limited'
    if re.search(r"sign in to continue|log in to continue|войдите, чтобы продолжить|для продолжения войдите|подтвердите номер",text,re.I):
        return 'login'
    return None

def answer(text,tag):
    # The prompt never contains a complete tagged line. Never copy page chrome or history.
    found=re.findall(r'(?m)^'+re.escape(tag)+r' (PASS|SAY [^\n]{1,500}|SAND [^\n]{1,115}) END[ \t]*$',text)
    return found[0] if len(found)==1 else None

async def run(page,name,task):
    url,selector=SITES[name]
    allowed={urlsplit(url).netloc}
    def safe():
        address=urlsplit(page.url)
        return address.scheme=='https' and address.netloc in allowed
    response=await page.goto(url,wait_until='domcontentloaded',timeout=40000)
    if response and response.status>=400:
        return dict(status='http-'+str(response.status))
    box=page.locator(selector+':visible')
    try:
        await box.first.wait_for(state='visible',timeout=18000)
        await page.wait_for_timeout(2200)
    except BrowserTimeout:
        pass
    body=page.locator('body')
    async def visible():
        return await body.inner_text(timeout=3000)
    initial=await visible()
    reason=blocked(initial)
    if reason:
        return dict(status=reason)
    if not safe() or await box.count()!=1 or not await box.is_editable():
        return dict(status='no-editor')
    if not task:
        return dict(status='ready',host=urlsplit(page.url).hostname)
    tag=task['tag']
    if not re.fullmatch('OH[0-9A-F]{10}',tag) or tag in initial or len(task['prompt'])>3500:
        return dict(status='invalid')
    await box.fill(task['prompt'],timeout=4500)
    actual=await box.evaluate('e=>e.value ?? e.innerText')
    if actual.strip()!=task['prompt'] or not safe():
        return dict(status='editor-changed')
    await box.press('Enter',timeout=4000)
    previous=None
    for _ in range(90):
        await page.wait_for_timeout(1250)
        if not safe():
            return dict(status='redirect')
        text=await visible()
        result=answer(text,tag)
        if result and result==previous:
            return dict(status='reply',reply=result)
        previous=result
        reason=blocked(text.replace(task['prompt'],''))
        if reason:
            return dict(status=reason)
    return dict(status='no-answer')

async def main(name,task):
    if name not in SITES or (name=='Kimi' and task is not None):
        return dict(status='manual')
    async with async_playwright() as runtime:
        profile=os.environ.get('OH_PROFILE','/profile')
        ctx=await runtime.firefox.launch_persistent_context(
            profile,accept_downloads=False,timeout=30000,
            firefox_user_prefs={'browser.cache.disk.enable':False,
                                'browser.sessionstore.privacy_level':2,
                                'browser.formfill.enable':False,
                                'places.history.enabled':False})
        try:
            page=await ctx.new_page()
            return await run(page,name,task)
        finally:
            await ctx.close()

if __name__=='__main__':
    try:
        task=json.load(sys.stdin) if sys.argv[2:]==['visit'] else None
        result=asyncio.run(main(sys.argv[1],task))
    except Exception as e:
        result=dict(status=type(e).__name__)

    print(json.dumps(result,ensure_ascii=False))
