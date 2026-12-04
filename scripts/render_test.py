from pathlib import Path
import os,re
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]; DOCS=ROOT/'docs'; css=(DOCS/'assets/site.css').read_text(); js=(DOCS/'assets/site.js').read_text()
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium'),args=['--no-sandbox'])
    def load(rel,width=1440,height=900):
        page=browser.new_page(viewport={'width':width,'height':height}); errors=[]; page.on('pageerror',lambda e:errors.append(str(e)))
        html=(DOCS/rel).read_text(); html=re.sub(r'<link[^>]+(?:site.css|favicon.svg)"[^>]*>','',html);html=re.sub(r'<script[^>]+site.js"[^>]*></script>','',html);html=html.replace('</head>',f'<style>{css}</style></head>');html=html.replace('</body>',f'<script>{js}</script></body>');page.set_content(html);return page,errors
    count=0
    for lang in ['en','ar']:
        for width in [320,390,768,1024,1440]:
            for route in ['','services/','services/b2b-lead-generation/','book-a-call/']:
                page,errors=load(lang+'/'+route+'index.html',width)
                assert not errors,errors
                assert page.evaluate('document.documentElement.scrollWidth <= innerWidth+1'),(lang,width,route,page.evaluate('document.documentElement.scrollWidth'))
                assert page.locator('html').get_attribute('dir')==('rtl' if lang=='ar' else 'ltr'); count+=1;page.close()
    print(f'PASS: {count} in-memory responsive checks at 320–1440 px in English and Arabic.')
    page,errors=load('en/index.html',390,844);menu=page.locator('.menu-toggle');menu.click();assert menu.get_attribute('aria-expanded')=='true';page.keyboard.press('Escape');assert menu.get_attribute('aria-expanded')=='false';assert not errors;page.close();print('PASS: Mobile menu opening and Escape closing.')
    for lang in ['en','ar']:
        page,errors=load(lang+'/book-a-call/index.html',390,844);form=page.locator('.lead-form');form.locator('button').click();assert form.locator('.status').inner_text()==''
        form.locator('#name').fill('Test Person');form.locator('#email').fill('invalid');form.locator('#company').fill('Test Co');form.locator('#service').select_option('seo');form.locator('button').click();assert form.locator('.status').inner_text()==''
        form.locator('#email').fill('test@example.com');form.locator('button').click();assert form.locator('.status').inner_text();assert form.locator('#name').input_value()==''
        n=page.locator('.newsletter');n.locator('input').fill('test@example.com');n.locator('button').click();assert n.locator('.status').inner_text();assert not errors;page.close()
    print('PASS: English/Arabic form required fields, invalid email, simulated success, reset and newsletter interaction. No JS exceptions.')
    for lang,width,height,name in [('en',1440,1000,'grow-branded-desktop.png'),('ar',390,844,'grow-branded-arabic-mobile.png')]:
        page,errors=load(lang+'/index.html',width,height);page.screenshot(path=str(ROOT.parent/name));page.close()
    browser.close()
