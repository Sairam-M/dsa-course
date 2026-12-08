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
        # step 1: type gaps (one wrong), pick wrong then right
        rows = B(0).locator('.trow')
        print(' rows:', rows.count(), [rows.nth(i).locator('.tv').inner_text() for i in range(rows.count())])
        rows.nth(0).locator('input').fill('17'); rows.nth(0).get_by_role('button', name='Check').click(); print(' typed 17:', co(0))
        for i in range(4):
            r = B(0).locator('.trow').nth(i); v = [int(x) for x in r.locator('.tv').inner_text().split(', ')]
            if r.locator('input').count(): r.locator('input').fill(str(max(v) - min(v))); r.get_by_role('button', name='Check').click()
        print(' all typed:', co(0))
        B(0).locator('.trow button').first.click(); print(' wrong pick:', co(0))
        B(0).locator('.trow', has_text='5, 7, 9').locator('button').click(); print(' right pick:', co(0), '|', B(0).locator('.tests').inner_text().replace(chr(10), ' '))
        # step 2: per packet, tap a wrong triplet then the window, then drop
        for s_ in range(5):
            ch = B(1).locator('.chip'); print(f'  packet {s_}: {ch.count()} triplets')
            if s_ == 0: ch.nth(ch.count() - 1).click(); print('  wrong:', co(1)[:220])
            ch.first.click(); print('  ', co(1)[:230])
            B(1).locator('button.btn.pri').click()
        print('  end:', co(1), '|', B(1).locator('p.small').inner_text())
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
        bo('Compare').click(); pg.wait_for_timeout(200)
        H = pg.locator('.board').nth(0); cell = lambda b, v: b.locator('.cells .cell').nth(v - 1)
        cell(H, 3).click(); print(' cross 3:', H.locator('.coach').inner_text())
        for v in (1, 9, 5, 15, 2, 12): cell(H, v).click()
        print(' all crossed:', H.locator('.coach').inner_text()[:90])
        cell(H, 9).click(); print(' tap crossed:', H.locator('.coach').inner_text())
        cell(H, 4).click(); print(' skip ahead:', H.locator('.coach').inner_text())
        for v in (3, 4, 6, 7, 8, 10): cell(H, v).click()
        print(' counted to 6th:', H.locator('.coach').inner_text()[:200])
        Sb = pg.locator('.board').nth(1)
        print(' sorted prompt:', Sb.locator('p').nth(1).inner_text())
        Sb.get_by_role('button', name='No, it stays').click(); print(' wrong:', Sb.locator('.coach').inner_text())
        for ans in (True, True, True, True, False):  # 1, 2, 5, 9 move it; 12 stops
            Sb.locator('.row button.btn').first.click() if ans else Sb.get_by_role('button', name='No, it stays').click()
            print('  ', Sb.locator('.coach').inner_text()[:230])
        pg.screenshot(path=f'/tmp/shots/31_compare_{W}.png', full_page=True); print(' compare overflow', over(), pg.evaluate('''()=>[...document.querySelectorAll("*")].filter(e=>e.getBoundingClientRect().right>W0).slice(0,5).map(e=>e.tagName+"."+e.className+" "+Math.round(e.getBoundingClientRect().right)+" "+(e.textContent||"").slice(0,40))'''.replace('W0', str(W+1))))
        bo('Code').click(); pg.wait_for_timeout(200); print(' code overflow', over())
        bo('Quiz').click(); pg.wait_for_timeout(200); print(' quiz items:', pg.locator('.q').count(), 'overflow', over())
        print(' errors', errs)
    b.close()
