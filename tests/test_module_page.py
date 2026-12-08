"""Modules entry page, Module 1 page, random practice page: flow, done rule, overflow, console errors."""
import pathlib
from playwright.sync_api import sync_playwright
U='file://'+str((pathlib.Path(__file__).parent/'..'/'dist'/'index.html').resolve())+'#/'
out=pathlib.Path('/tmp/shots');out.mkdir(exist_ok=True)
errs=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium')
    for w in (360,390):
        pg=b.new_page(viewport={'width':w,'height':800});pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('console',lambda m:m.type=='error' and errs.append(m.text))
        ov=lambda tag:print(f'  [{tag}] overflow',pg.evaluate('document.documentElement.scrollWidth')-w)
        pg.goto(U);pg.wait_for_timeout(300);print(w,'entry:',pg.locator('.mod').count(),'modules,',pg.locator('.mod.off').count(),'coming soon');ov('entry')
        pg.screenshot(path=str(out/f'entry_{w}.png'),full_page=True)
        pg.click('a.mod');pg.wait_for_timeout(200);print(' module url',pg.url.split('#')[1],'| rp buttons open',pg.locator('a.btn',has_text='random practice').count(),'locked',pg.locator('button[disabled]',has_text='Random practice').count(),'| problems on module page',pg.locator('.rp').count());ov('module')
        pg.screenshot(path=str(out/f'module_{w}.png'),full_page=True)
        pg.click('a.btn:has-text("random practice")');pg.wait_for_timeout(200)
        print(' rp url',pg.url.split('#')[1],'| intro open',pg.evaluate("document.querySelector('details.rphow').open"),'| problems',pg.locator('.rp').count());ov('rp')
        pg.screenshot(path=str(out/f'rp_{w}.png'),full_page=True)
        cb=pg.locator('.rp input[type=checkbox]').first;print(' tick locked',cb.is_disabled())
        pg.locator('.rp textarea').first.fill('Two pointers from both ends, swap vowels, O(n).');cb.check()
        print(' after:',pg.locator('.rpafter').first.inner_text(),'|',pg.locator('p.small.muted').first.inner_text())
        pg.reload();pg.wait_for_timeout(200);print(' reload: intro open',pg.evaluate("document.querySelector('details.rphow').open"),'ticked',pg.locator('.rp input[type=checkbox]').first.is_checked())
        pg.click('.top .crumb');pg.wait_for_timeout(200);print(' back to',pg.url.split('#')[1],'| button',pg.locator('a.btn',has_text='random practice').first.inner_text())
        pg.goto(U+'rp/1/end');pg.wait_for_timeout(200);print(' locked set url ->',pg.url.split('#')[1])
        pg.goto(U+'s/1');pg.wait_for_timeout(200);print(' segment crumb',pg.locator('.top .crumb').inner_text(),'| last row href',pg.locator('a.part').last.get_attribute('href'))
        pg.close()
print('errors',errs)
