from pathlib import Path
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from functools import partial
import threading, os
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]; results=[]
class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*args): pass
server=ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT.parent)))
threading.Thread(target=server.serve_forever,daemon=True).start(); base=f'http://127.0.0.1:{server.server_port}/{ROOT.name}/docs/'
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium'),args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1440,'height':1000}); errors=[]; bad=[]; external=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('response',lambda r:bad.append(f'{r.status} {r.url}') if r.status>=400 else None)
    page.on('request',lambda r:external.append(r.url) if not r.url.startswith(base) else None)
    for f in sorted((ROOT/'docs').rglob('*.html')):
        res=page.goto(base+f.relative_to(ROOT/'docs').as_posix()); assert res.status==200
    results.append('All 68 HTML files loaded over HTTP under a repository-style subpath.')
    for lang in ['en','ar']:
        for width in [320,390,768,1024,1440]:
            page.set_viewport_size({'width':width,'height':900})
            for route in ['', 'services/', 'services/b2b-lead-generation/', 'book-a-call/']:
                page.goto(base+lang+'/'+route+'index.html')
                assert page.evaluate('document.documentElement.scrollWidth <= innerWidth+1'),(lang,width,route,page.evaluate('document.documentElement.scrollWidth'))
            assert page.locator('html').get_attribute('dir')==('rtl' if lang=='ar' else 'ltr')
        results.append(f'{lang}: 20 responsive page checks passed (320–1440 px).')
    page.set_viewport_size({'width':390,'height':844});page.goto(base+'en/index.html');menu=page.locator('.menu-toggle');menu.click();assert menu.get_attribute('aria-expanded')=='true';page.keyboard.press('Escape');assert menu.get_attribute('aria-expanded')=='false';menu.click();page.locator('nav a').first.click();assert '/en/services/' in page.url
    page.locator('.lang').click();assert '/ar/services/' in page.url;page.locator('.lang').click();assert '/en/services/' in page.url
    results.append('Mobile menu, Escape close, navigation and reciprocal page-level language switching passed.')
    for lang in ['en','ar']:
        page.goto(base+lang+'/book-a-call/index.html'); form=page.locator('.lead-form');form.locator('button').click(); assert form.locator('.status').inner_text()==''
        form.locator('#name').fill('Test Person');form.locator('#email').fill('invalid');form.locator('#company').fill('Test Co');form.locator('#service').select_option('seo');form.locator('button').click();assert form.locator('.status').inner_text()==''
        form.locator('#email').fill('test@example.com');form.locator('button').click();assert form.locator('.status').inner_text();assert form.locator('#name').input_value()=='';assert '?' not in page.url
        n=page.locator('.newsletter');n.locator('input').fill('test@example.com');n.locator('button').click();assert n.locator('.status').inner_text();assert '?' not in page.url
    results.append('English/Arabic forms: required fields, invalid email, simulated success, reset and newsletter passed; no query leakage.')
    page.set_viewport_size({'width':1440,'height':1000});page.goto(base+'en/index.html');page.screenshot(path=str(ROOT.parent/'grow-branded-desktop.png'),full_page=False)
    page.set_viewport_size({'width':390,'height':844});page.goto(base+'ar/index.html');page.screenshot(path=str(ROOT.parent/'grow-branded-arabic-mobile.png'),full_page=False)
    assert not errors, errors; assert not bad,bad;assert not external,external
    results.append('No JavaScript exceptions, failed HTTP responses or external requests during browser tests.')
    browser.close()
server.shutdown(); print('\n'.join(results))
