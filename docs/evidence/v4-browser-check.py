from playwright.sync_api import sync_playwright
from pathlib import Path
import json
root=Path(__file__).resolve().parents[2]/'src'; out=Path(__file__).resolve().parent
results=[]
def record(name, ok, details):
 results.append(dict(name=name,passed=bool(ok),details=details)); print(name,ok,details,flush=True)
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=__import__('os').environ.get('CHROMIUM_PATH','/usr/bin/chromium'),args=['--no-sandbox']); print('Chromium',b.version)
 p=b.new_page(viewport={'width':1440,'height':900},reduced_motion='reduce'); errors=[]; p.on('pageerror',lambda e:errors.append(str(e)))
 html=(root/'index.html').read_text().replace('<link rel="stylesheet" href="styles.css" />','<style>'+ (root/'styles.css').read_text()+'</style>').replace('<script src="translations.js"></script>','<script>'+ (root/'translations.js').read_text()+'</script>').replace('<script src="app.js"></script>','<script>'+ (root/'app.js').read_text()+'</script>'); p.set_content(html); p.add_style_tag(content='html {scroll-behavior:auto !important}')
 keys=p.evaluate('Object.fromEntries(Object.entries(I18N).map(([k,v])=>[k,Object.keys(v).length]))'); record('dictionary',len(set(keys.values()))==1,keys)
 for lang in ['en','ru','kk']:
  p.get_by_test_id('lang-'+lang).click(); d=p.evaluate('''() => {const l=document.documentElement.lang; return {lang:l,title:document.title,missing:[...document.querySelectorAll('[data-i18n]')].filter(e=>e.textContent!==I18N[l][e.dataset.i18n]).map(e=>e.dataset.i18n),aria:[...document.querySelectorAll('[data-i18n-aria]')].filter(e=>e.getAttribute('aria-label')!==I18N[l][e.dataset.i18nAria]).length,navLabel:document.querySelector('nav').getAttribute('aria-label'),pressed:[...document.querySelectorAll('[aria-pressed=true]')].map(e=>e.dataset.lang),sections:[...document.querySelectorAll('[data-section]')].map(e=>e.dataset.section)}}'''); record('locale-'+lang,d['lang']==lang and not d['missing'] and not d['aria'] and d['pressed']==[lang],d)
  p.screenshot(path=str(out/f'v4-desktop-{lang}.png'))
 
 for lang,expected in [('en','Main navigation'),('ru','Основная навигация'),('kk','Негізгі навигация')]:
  p.get_by_test_id('lang-'+lang).click(); actual=p.locator('nav').get_attribute('aria-label'); record('nav-label-'+lang,actual==expected,actual)
  link=p.locator('#contact a'); record('contact-'+lang,link.get_attribute('href')=='https://github.com/Kaz-y-bek' and link.get_attribute('target')=='_blank' and 'noopener' in link.get_attribute('rel') and link.inner_text().strip()==p.evaluate('I18N[document.documentElement.lang]["ui.projectLink"]'),link.inner_text())
 for w in [375,440,1024,1319,1320,1440]:
  p.set_viewport_size({'width':w,'height':900 if w>=720 else 667});
  for lang in ['en','ru','kk']:
   p.get_by_test_id('lang-'+lang).click(); d=p.evaluate('''() => {const a=document.querySelector('.monogram').getBoundingClientRect(),n=document.querySelector('.nav-links'),r=n.getBoundingClientRect(),s=document.querySelector('.lang-switch').getBoundingClientRect();return {width:innerWidth,scroll:document.documentElement.scrollWidth,body:document.body.scrollWidth,nav:getComputedStyle(n).display,overlap:getComputedStyle(n).display!=='none'&&(a.right>r.left||r.right>s.left),controls:[...document.querySelectorAll('.lang-switch button')].every(e=>e.getBoundingClientRect().right<=innerWidth)}}'''); record(f'layout-{w}-{lang}',d['scroll']==w and d['body']==w and not d['overlap'] and d['controls'],d)
 p.set_viewport_size({'width':375,'height':667}); p.get_by_test_id('lang-ru').click(); m=p.get_by_test_id('menu'); n=p.locator('#nav-links'); record('resize-close',not n.is_visible(),'desktop to mobile'); p.screenshot(path=str(out/'v4-mobile-ru-closed.png'))
 m.click(); record('menu-open',n.is_visible() and m.get_attribute('aria-expanded')=='true','visible and expanded'); p.screenshot(path=str(out/'v4-mobile-ru-open.png'))
 m.click(); record('menu-toggle-close',not n.is_visible(),'second click'); m.click(); p.keyboard.press('Escape'); record('menu-escape',not n.is_visible() and m.evaluate('(e)=>e===document.activeElement'),'closed and focus restored'); m.click(); p.locator('.monogram').click(); record('menu-outside',not n.is_visible(),'clicked logo outside nav'); m.click(); p.evaluate('window.scrollTo(0,300)'); p.wait_for_timeout(200); record('menu-scroll',not n.is_visible(),'scroll to 300'); p.evaluate('window.scrollTo(0,0)')
 for w in [375,1440]:
  p.set_viewport_size({'width':w,'height':667 if w==375 else 900}); p.get_by_test_id('lang-en').click(); targets=[]
  for section in ['intro','education','subjects','activities','projects','plans','contact','privacy']:
   if w==375 and not n.is_visible(): m.click()
   n.locator(f'a[href="#{section}"]').click(); p.wait_for_timeout(100); targets.append(p.evaluate('location.hash')=='#'+section and (w!=375 or not n.is_visible()))
  record('anchors-'+str(w),all(targets),targets)
 p=b.new_page(viewport={'width':375,'height':667}); p.on('pageerror',lambda e:errors.append(str(e))); p.set_content(html); m=p.get_by_test_id('menu'); n=p.locator('#nav-links'); p.keyboard.press('Tab'); skip=p.evaluate('document.activeElement.className'); p.keyboard.press('Tab'); p.keyboard.press('Tab'); focused=p.evaluate('document.activeElement.dataset.testid'); p.keyboard.press('Enter'); record('keyboard',skip=='skip-link' and focused=='menu' and n.is_visible(),[skip,focused,n.is_visible()]); p.keyboard.press('Escape'); p.keyboard.press('Tab'); p.keyboard.press('Space'); record('keyboard-language',p.evaluate('document.documentElement.lang')=='kk',p.evaluate('document.documentElement.lang'))
 record('errors',not errors,errors); record('form-and-images',p.locator('form').count()==0 and p.locator('img:not([alt])').count()==0,{'forms':p.locator('form').count(),'images':p.locator('img').count()}); b.close()
(out/'v4-browser-results.json').write_text(json.dumps(results,ensure_ascii=False,indent=2))
