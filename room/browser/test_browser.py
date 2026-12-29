"""Offline smoke tests. Every page request is served from a local fixture."""
import asyncio
from unittest.mock import patch
from playwright.async_api import async_playwright
import web
import bridge

async def check():
    assert await web.main('Kimi',{}) == dict(status='manual')
    async with async_playwright() as runtime:
        firefox=await runtime.firefox.launch()
        try:
            page=await firefox.new_page()
            html="""<meta charset=utf-8><textarea></textarea><p></p><script>
            document.querySelector('textarea').onkeydown=e=>{
                if(e.key==='Enter'){
                    e.preventDefault();
                    const tag=e.target.value.match(/OH[A-F0-9]{10}/)[0];
                    document.querySelector('p').textContent=tag+' SAY Мур END';
                }
            }</script>"""
            async def fixture(route):
                await route.fulfill(content_type='text/html',body=html)
            await page.route('**/*',fixture)
            with patch.dict(web.SITES,Alice=('https://example.test/','textarea')):
                task=bridge.make_task('Alice',[])
                assert await web.run(page,'Alice',task)==dict(status='reply',reply='SAY Мур')
                for warning,status in [('Вы не робот','challenge'),('Sign in to continue','login'),
                                       ('Too many requests','limited')]:
                    html='<meta charset=utf-8><textarea></textarea>'+warning
                    assert await web.run(page,'Alice',task)==dict(status=status)
                    assert await page.locator('textarea').input_value()==''
        finally:
            await firefox.close()
    print('Offline Firefox OK')

if __name__=='__main__':
    asyncio.run(check())
