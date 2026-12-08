"""3.2: comparator boards (learn right and wrong, challenge right and wrong), code, quiz, try part. Run after python3 build.py. Screenshots go to /tmp/shots."""
import os, re
from playwright.sync_api import sync_playwright
U = 'file://' + os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'dist')) + '/index.html#/p/'
POS = {2: 0, 1: 1, 8: 2}
KEYS = {'asc': lambda t: int(t), 'desc': lambda t: -int(t), 'words': lambda t: (len(t), t),
        'order': lambda t: (POS.get(int(t), 3), int(t)), 'marks': lambda t: (-int(t.split()[1]), t.split()[0])}
os.makedirs('/tmp/shots', exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch(**({'executable_path': '/opt/pw-browsers/chromium'} if os.path.exists('/opt/pw-browsers/chromium') else {}))
    for W, lang in ((360, 'Java'), (390, 'Python')):
        pg = b.new_page(viewport={'width': W, 'height': 800}); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: m.type == 'error' and errs.append(m.text))
        bo = lambda t: pg.get_by_role('button', name=t, exact=True)
        over = lambda: pg.evaluate('document.documentElement.scrollWidth > window.innerWidth')
        pg.goto(U + '3.2'); pg.wait_for_timeout(400); bo(lang).first.click()
        print(f'== {W}px {lang} tabs:', pg.locator('.steps').inner_text().replace('\n', ' | '))
        def solve(brd, key, wrong_at=None, verbose=True):
            n = 0
            while brd.locator('.cell.hi').count() == 2:
                hi = brd.locator('.cell.hi'); t = [hi.nth(i).inner_text().replace('\n', ' ').strip() for i in range(2)]
                t = [re.sub(r'\s+(1st|2nd|3rd|after)$', '', x) for x in t]
                right = 1 if key(t[1]) < key(t[0]) else 0
                pick = 1 - right if n == wrong_at else right
                hi.nth(pick).click(); n += 1
                if verbose: print(f'   {t} -> {t[pick]}:', brd.locator('.coach').inner_text()[:170])
                if n > 20: break
            return n
        B = lambda i: pg.locator('.board').nth(i)
        print(' run asc (one wrong):'); solve(B(0), KEYS['asc'], wrong_at=0)
        print('  done:', B(0).locator('.coach').inner_text())
        B(0).get_by_role('button', name='Same numbers, big to small').click()
        print(' run desc:'); solve(B(0), KEYS['desc'], verbose=False); print('  done:', B(0).locator('.coach').inner_text())
        print(' words:'); solve(B(1), KEYS['words']); print('  done:', B(1).locator('.coach').inner_text())
        print(' learn overflow', over()); pg.screenshot(path=f'/tmp/shots/32_learn_{W}.png', full_page=True)
        bo('Challenge').click(); pg.wait_for_timeout(200); brd = pg.locator('.board').first
        print(' chal order, one wrong:'); solve(brd, KEYS['order'], wrong_at=2)
        print('  tests:', brd.locator('.tests').inner_text().replace('\n', ' '), '|', brd.locator('.coach').inner_text())
        brd.get_by_role('button', name='Start over').click(); brd.get_by_role('button', name='Hint').click()
        print('  hint:', brd.locator('.coach').inner_text(), '|', brd.locator('.cells').inner_text().replace('\n', ' '))
        solve(brd, KEYS['order'], verbose=False); print('  right:', brd.locator('.tests').inner_text().replace('\n', ' '), '|', brd.locator('.coach').inner_text())
        pg.screenshot(path=f'/tmp/shots/32_chal_order_{W}.png', full_page=True)
        brd.get_by_role('button', name='Marks').click(); print(' marks:'); solve(brd, KEYS['marks'])
        print('  tests:', brd.locator('.tests').inner_text().replace('\n', ' '), '|', brd.locator('.coach').inner_text())
        print(' chal overflow', over(), '| step ticks:', pg.locator('.steps').inner_text().replace('\n', ' | ')); pg.screenshot(path=f'/tmp/shots/32_chal_marks_{W}.png', full_page=True)
        bo('Code').click(); pg.wait_for_timeout(200); print(' code overflow', over(), pg.locator('pre').first.inner_text()[:80].replace('\n', ' / ')); pg.screenshot(path=f'/tmp/shots/32_code_{W}.png', full_page=True)
        bo('Quiz').click(); pg.wait_for_timeout(200); print(' quiz overflow', over(), 'items', pg.locator('.q').count() if pg.locator('.q').count() else '?'); pg.screenshot(path=f'/tmp/shots/32_quiz_{W}.png', full_page=True)
        pg.goto(U + '3.2.1'); pg.wait_for_timeout(300); print(' try:', pg.locator('.pracrow').count(), 'rows; overflow', over()); pg.screenshot(path=f'/tmp/shots/321_{W}.png', full_page=True)
        print(' errors:', errs)
