import os, sys, subprocess, socket, time
from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]
with socket.socket() as s:s.bind(('127.0.0.1',0));port=s.getsockname()[1]
server=subprocess.Popen([sys.executable,'-m','http.server',str(port),'--bind','127.0.0.1','--directory',str(root)],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
try:
 time.sleep(.4)
 with sync_playwright() as p:
  opts={'executable_path':os.environ['CHROMIUM_PATH']} if os.environ.get('CHROMIUM_PATH') else {}
  b=p.chromium.launch(**opts); page=b.new_page(viewport={'width':390,'height':844}); errors=[]; external=[]
  page.on('pageerror',lambda e:errors.append(str(e)));page.on('request',lambda r:external.append(r.url) if not r.url.startswith(f'http://127.0.0.1:{port}/') else None)
  page.goto(f'http://127.0.0.1:{port}/');page.get_by_role('heading',name='NEWS2 · Lernrechner').wait_for()
  assert page.locator('input[name=af]').input_value()==''
  page.get_by_role('button',name='Berechnen').click();assert not page.locator('.score').count()
  for k,v in {'af':'26','rr':'98','spo':'93','pulse':'118','temp':'38.5'}.items():page.locator(f'input[name={k}]').fill(v)
  page.locator('select[name=oxygen]').select_option('no');page.locator('select[name=avpu]').select_option('A');page.get_by_role('button',name='Berechnen').click();assert '10 / 20' in page.locator('.score').inner_text()
  page.locator('select[name=scale]').select_option('2');page.get_by_role('button',name='Berechnen').click();assert 'erfordert' in page.locator('.error').inner_text()
  page.locator('input[name=confirmed]').check();page.get_by_role('button',name='Berechnen').click();assert '8 / 20' in page.locator('.score').inner_text()
  page.get_by_role('button',name='Zurücksetzen').click();assert not page.locator('.score').count()
  page.get_by_role('button',name='Verlauf löschen').click();assert not page.get_by_text('Übungsverlauf').count()
  page.get_by_role('button',name='qSOFA',exact=True).click();page.locator('input[name=af]').fill('22');page.locator('input[name=rr]').fill('100');page.locator('select[name=altered]').select_option('yes');page.get_by_role('button',name='Berechnen').click();assert '3 / 3' in page.locator('.score').inner_text()
  page.get_by_role('button',name='Lernfragen').click();page.get_by_role('button',name='Antwort prüfen').click();assert 'Bitte eine Antwort' in page.locator('.result').inner_text()
  for _ in range(12):
   page.locator('input[name=answer]').first.check();page.get_by_role('button',name='Antwort prüfen').click();page.get_by_role('button',name='Weiter').click()
  assert 'von 12 richtig' in page.locator('.score').inner_text()
  page.get_by_role('button',name='Falltraining').click();page.get_by_role('button',name='Fall starten').first.click()
  for _ in range(3):
   page.locator('input[name=answer]').first.check();page.get_by_role('button',name='Antwort prüfen').click();page.get_by_role('button',name='Weiter').click()
  assert 'von 3 richtig' in page.locator('.score').inner_text();assert not errors,errors;assert not external,external
  page.get_by_role('button',name='NEWS2',exact=True).click();assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  if os.environ.get('SCREENSHOT'):page.screenshot(path=os.environ['SCREENSHOT'],full_page=True)
  b.close();print('Browser: all workflows passed; no JS errors, no external requests, no horizontal overflow at 390 px.')
finally:server.terminate();server.wait()
