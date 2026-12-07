"""3.1: staged Learn boards, challenge right and wrong, compare, code, quiz. Run after python3 build.py. Screenshots go to /tmp/shots."""
import os
from playwright.sync_api import sync_playwright
U = 'file://' + os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'dist')) + '/index.html#/p/'
SCEN = [([43, 12, 58, 38, 27, 20, 45, 40], 4), ([90, 15, 61, 47, 8, 55, 30, 76], 2)]
os.makedirs('/tmp/shots', exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch(**({'executable_path': '/opt/pw-browsers/chromium'} if os.path.exists('/opt/pw-browsers/chromium') else {}))
    for W, lang in ((360, 'Java'), (390, 'Python')):
        pg = b.new_page(viewport={'width': W, 'height': 800}); errs = []; taps = [0]
        pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: m.type == 'error' and errs.append(m.text))
        bo = lambda t: pg.get_by_role('button', name=t, exact=True)
        over = lambda: pg.evaluate('document.documentElement.scrollWidth > window.innerWidth')
        pg.goto(U + '3.1'); pg.wait_for_timeout(400); bo(lang).first.click()
        print(f'== {W}px {lang} tabs:', pg.locator('.steps').inner_text().replace('\n', ' | '))
        B = lambda i: pg.locator('.board').nth(i)
        co = lambda i: B(i).locator('.coach').inner_text()
        c0 = lambda j: B(0).locator('.cells .cell').nth(j).click()
        # step 1: pick 3 of 4, repeat, then all groups
        for j in (0, 1, 2): c0(j)
        print(' pick first:', co(0)[:160])
        B(0).locator('.opts button', has_text='17').first.click(); print(' gap wrong (12+5):', co(0)[:120])
        B(0).get_by_role('button', name='7', exact=True).last.click(); print(' gap right:', co(0)[:160])
        for j in (0, 1): c0(j)
        c0(1); print(' untap:', co(0)); c0(1); c0(2); print(' repeat:', co(0)[:80])
        for g in ((0, 1, 3), (0, 2, 3), (1, 2, 3)):
            for j in g: c0(j)
        print(' all:', co(0)[:200], '| goals:', B(0).locator('.tests').inner_text().replace('\n', ' '))
        # step 2: guess
        B(1).get_by_role('button', name='210', exact=True).click()
        print(' guess wrong:', B(1).locator('.msg').last.inner_text()[:220], '| table shown:', B(1).locator('table').is_visible())
        B(1).get_by_role('button', name='35', exact=True).click()
        print(' guess right:', B(1).locator('.msg').last.inner_text()[:80], '| table:', B(1).locator('table').inner_text().replace(chr(10), ' ').replace(chr(9), ' '))
        # step 3: slide
        c2 = lambda j: B(2).locator('.cells .cell').nth(j).click()
        for j in (1, 2, 3): c2(j)
        print(' slide no-2:', co(2)[:100])
        for j in (0, 1, 3): c2(j)
        print(' slide skip:', co(2)[:200])
        for j in (0, 1, 2): c2(j)
        print(' slide ok:', co(2)[:200])
        for w in range(1, 5):
            B(2).locator('button.btn.pri').click(); print('  prompt:', B(2).locator('p').first.inner_text())
            if w == 1: c2(w + 3); print('  wrong last:', co(2)[:150])
            c2(w + 2); print('  ', co(2)[:150])
        B(2).locator('button.btn.pri').click(); print('  end:', co(2))
        print(' learn overflow', over()); pg.screenshot(path=f'/tmp/shots/31_learn_{W}.png', full_page=True)
        # challenge
        bo('Challenge').click(); pg.wait_for_timeout(200)
        brd = pg.locator('.board').first; tc = lambda j: brd.locator('.cells .cell').nth(j).click()
        for k, (arr, m) in enumerate(SCEN):
            brd.locator('.tabs button').nth(k).click(); n = len(arr)
            tc(0); print(f' tab{k} tap unsorted:', brd.locator('.coach').inner_text()[:100])
            bo('Sort the packets').click(); tc(n - 1); print('  too late start:', brd.locator('.coach').inner_text()[:100])
            for j in range(n - m): tc(j)
            bo('Give out the best window').click(); print('  missed last ->', brd.locator('.tests').inner_text().replace('\n', ' '), '|', brd.locator('.coach').inner_text()[:150])
            bo('Start over').click(); t = 0
            bo('Sort the packets').click(); t += 1
            for j in range(n - m + 1): tc(j); t += 1
            bo('Give out the best window').click(); t += 1
            print(f'  right in {t} taps ->', brd.locator('.tests').inner_text().replace('\n', ' '), '|', brd.locator('.coach').inner_text()[:170])
        print(' tabs:', pg.locator('.steps').inner_text().replace('\n', ' | '), 'overflow', over())
        pg.screenshot(path=f'/tmp/shots/31_chal_{W}.png', full_page=True)
        bo('Compare').click(); pg.wait_for_timeout(200); print(' compare overflow', over())
        bo('Code').click(); pg.wait_for_timeout(200); print(' code overflow', over())
        bo('Quiz').click(); pg.wait_for_timeout(200); print(' quiz items:', pg.locator('.q').count(), 'overflow', over())
        print(' errors', errs)
    b.close()
