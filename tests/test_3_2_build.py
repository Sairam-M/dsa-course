"""3.2 bridge boards: fill blanks wrong then right, run, in all three languages at 360 and 390."""
import os
from playwright.sync_api import sync_playwright
U = 'file://' + os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'dist')) + '/index.html#/p/3.2'
RIGHT = {'Python': (['len(w)', 'w'], ['last', 'x']), 'Java': (['Integer.compare(x.length(), y.length())', 'x.compareTo(y)'], ['last', 'Integer.compare(x, y)']), 'C++': (['x.size() < y.size()', 'x < y'], ['last', 'x < y'])}
WRONG = {'Python': (['len(w)', '0'], ['0', 'x']), 'Java': (['Integer.compare(y.length(), x.length())', 'x.compareTo(y)'], ['last', '0']), 'C++': (['x.size() < y.size()', 'x > y'], ['-1', 'x < y'])}
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/opt/pw-browsers/chromium')
    for W, lang in ((360, 'Java'), (390, 'Python'), (360, 'C++')):
        pg = b.new_page(viewport={'width': W, 'height': 800}); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: m.type == 'error' and errs.append(m.text))
        over = lambda: pg.evaluate('document.documentElement.scrollWidth > window.innerWidth')
        pg.goto(U); pg.wait_for_timeout(400); pg.get_by_role('button', name=lang, exact=True).first.click()
        def play(brd, picks, tag):
            for i, t in enumerate(picks):
                brd.locator('.chips').nth(i).get_by_role('button', name=t, exact=True).click()
            brd.get_by_role('button', name='Run it on the items').click()
            print(f'  {tag}:', brd.locator('pre.buildcode').inner_text().replace('\n', ' / ')[:140], '||', brd.locator('.coach').inner_text()[:200], '|', brd.locator('.tests').inner_text().replace('\n', ' '))
        print(f'== {W} {lang}')
        brd = pg.locator('.board').filter(has_text='Step 3: from your answers to code')
        play(brd, WRONG[lang][0], 'words wrong'); play(brd, RIGHT[lang][0], 'words right')
        brd.screenshot(path=f'/tmp/shots/32_build_words_{W}_{lang}.png')
        print('  learn overflow', over())
        pg.get_by_role('button', name='Code', exact=True).click(); pg.wait_for_timeout(200)
        brd = pg.locator('.board').filter(has_text='Build the key')
        play(brd, WRONG[lang][1], 'order wrong'); play(brd, RIGHT[lang][1], 'order right')
        brd.screenshot(path=f'/tmp/shots/32_build_ord_{W}_{lang}.png')
        print('  code overflow', over(), 'errors', errs)
