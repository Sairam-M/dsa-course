import pathlib,sys
from playwright.sync_api import sync_playwright
U='file://'+str((pathlib.Path(__file__).parent/'..'/'dist'/'index.html').resolve())+'#/'
out=pathlib.Path('/tmp/shots');out.mkdir(exist_ok=True)
errs=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium')
    for w in (360,390):
        pg=b.new_page(viewport={'width':w,'height':800});pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('console',lambda m:m.type=='error' and errs.append(m.text))
        pg.goto(U);pg.wait_for_timeout(300)
        print(w,'h1',pg.locator('h1').inner_text(),'| overflow',pg.evaluate('document.documentElement.scrollWidth')-w)
        print(' textareas',pg.locator('.rp textarea').count(),'locks',pg.locator('.lock').count())
        cb=pg.locator('.rp input[type=checkbox]').first
        print(' tick disabled before approach:',cb.is_disabled(), '| hint:',pg.locator('.rp .ticks .small').first.inner_text())
        pg.locator('.rp textarea').first.fill('short')
        print(' after 5 chars disabled:',cb.is_disabled())
        pg.locator('.rp textarea').first.fill('Two pointers from both ends; skip non-vowels, swap vowels. O(n) time.')
        print(' after approach disabled:',cb.is_disabled());cb.check()
        print(' after link:',pg.locator('.rpafter').first.inner_text(),'| count:',pg.locator('.rptitle').first.inner_text())
        print(' leaks wild/ac?', 'wild' in pg.content(), '84.6' in pg.content())
        pg.screenshot(path=str(out/f'module_{w}.png'),full_page=True)
        pg.reload();pg.wait_for_timeout(300);print(' persisted:',pg.locator('.rp input[type=checkbox]').first.is_checked(),pg.locator('.rp textarea').first.input_value()[:12])
        pg.click('text=Open segment');pg.wait_for_timeout(200);print(' segment url',pg.url.split('#')[1],'| crumb',pg.locator('.top .crumb').inner_text(),'| rp row',pg.locator('a.part').last.inner_text())
        pg.screenshot(path=str(out/f'segment_{w}.png'),full_page=True)
        pg.goto(U+'p/2.3');pg.wait_for_timeout(200);print(' part crumb',pg.locator('.top .crumb').inner_text())
        pg.click('.top .crumb');pg.wait_for_timeout(200);print(' back to',pg.url.split('#')[1])
        pg.evaluate("document.documentElement.dataset.theme='dark'");pg.goto(U);pg.wait_for_timeout(200);pg.screenshot(path=str(out/f'module_dark_{w}.png'),full_page=False)
        pg.close()
print('errors',errs)
