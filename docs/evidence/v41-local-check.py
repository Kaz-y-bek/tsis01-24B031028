from pathlib import Path
from playwright.sync_api import sync_playwright
import re
import json, os
root=Path(__file__).resolve().parents[2]/'src'; out=Path(__file__).parent
results=[]
# Isolated local Chromium: inline exact exported assets; verify version strings separately.
raw=(root/'index.html').read_text(); versions=all(name+'?v=4.1' in raw for name in ('styles.css','translations.js','app.js'))
html=raw.replace('<link rel="stylesheet" href="styles.css?v=4.1" />','<style>'+(root/'styles.css').read_text()+'</style>').replace('<script src="translations.js?v=4.1"></script>','<script>'+(root/'translations.js').read_text()+'</script>').replace('<script src="app.js?v=4.1"></script>','<script>'+(root/'app.js').read_text()+'</script>')
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium'),args=['--no-sandbox'])
 for width in [375,1440]:
  p=b.new_page(viewport={'width':width,'height':800},reduced_motion='reduce');errors=[];p.on('pageerror',lambda e:errors.append(str(e)));p.set_content(html)
  for lang,expected in [('en','My GitHub profile:'),('ru','Мой профиль на GitHub:'),('kk','Менің GitHub профилім:')]:
   p.get_by_test_id('lang-'+lang).click();d=p.evaluate('''() => ({prefix:document.querySelector('#contact p').textContent,display:getComputedStyle(document.querySelector('.contact-link')).display,lang:document.documentElement.lang,overflow:document.documentElement.scrollWidth>innerWidth,href:document.querySelector('.contact-link').getAttribute('href'),sections:document.querySelectorAll('[data-section]').length})''');ok=d['prefix']==expected and d['display']=='inline-flex' and d['lang']==lang and not d['overflow'] and d['href']=='https://github.com/Kaz-y-bek' and d['sections']==8;results.append(dict(check=f'{width}-{lang}',passed=ok,observed=d))
  results.append(dict(check=f'{width}-asset-version-and-errors',passed=versions and not errors,version_strings_present=versions,errors=errors));p.close()
 b.close()
(out/'v41-local-results.json').write_text(json.dumps({'method':'Isolated Chromium with inlined exported assets and static URL check; actual HTTP navigation was blocked by environment; not a live hosting test','checks':results},ensure_ascii=False,indent=2));print(sum(x['passed'] for x in results),'/',len(results));assert all(x['passed'] for x in results)
