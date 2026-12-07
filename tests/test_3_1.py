"""3.1: toy, challenge right and wrong, compare, code, quiz. Run after python3 build.py. Screenshots go to /tmp/shots."""
import os
from playwright.sync_api import sync_playwright
U = 'file://' + os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'dist')) + '/index.html#/p/'
SCEN = [([41, 18, 52, 35, 60, 38, 33], 3), ([27, 64, 30, 12, 45, 33, 70, 29], 4), ([90, 15, 61, 47, 8, 55, 30], 2)]
with sync_playwright() as p:
    b = p.chromium.launch(**({'executable_path': '/opt/pw-browsers/chromium'} if os.path.exists('/opt/pw-browsers/chromium') else {}))
    for W, lang in ((360, 'Java'), (390, 'Python')):
        pg = b.new_page(viewport={'width': W, 'height': 800}); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: m.type == 'error' and errs.append(m.text))
        bo = lambda t: pg.get_by_role('button', name=t, exact=True)
        co = lambda: pg.locator('.coach:visible').last.inner_text()
        co1 = lambda: pg.locator('.board').first.locator('.coach').inner_text()
        T = lambda: pg.locator('.tests:visible').last.inner_text().replace('\n', ' ')
        over = lambda: pg.evaluate('document.documentElement.scrollWidth > window.innerWidth')
        pg.goto(U + '3.1'); pg.wait_for_timeout(400); bo(lang).first.click()
        print(f'== {W}px {lang} tabs:', pg.locator('.steps').inner_text().replace('\n', ' | '), 'overflow', over())
        cells = lambda: pg.locator('.board').first.locator('.cells .cell')
        # toy: unsorted group, sort, skipping group, window
        for i in (0, 1, 4): cells().nth(i).click()
        print(' toy unsorted:', co1()[:140])
        bo('Sort the packets').first.click()
        for i in (0, 2, 4): cells().nth(i).click()
        print(' toy skip:', co1()[:220])
        for i in (0, 1, 2): cells().nth(i).click()
        print(' toy window:', co1()[:140])
        pg.screenshot(path=f'/tmp/shots/31_learn_{W}.png', full_page=True)
        st = pg.locator('.board').nth(1)
        for _ in range(8):
            nx = st.get_by_role('button', name='Next step')
            if nx.is_disabled(): break
            nx.click()
        print(' window steps end:', st.locator('.coach').inner_text())
        print(' learn overflow', over())
        # challenge
        bo('Challenge').click(); pg.wait_for_timeout(200)
        brd = pg.locator('.board').first; tc = lambda: brd.locator('.cells .cell')
        def windows(m, n, skip=None):
            for i in range(n - m + 1):
                if i == skip: continue
                for j in range(i, i + m): tc().nth(j).click()
        for k, (arr, m) in enumerate(SCEN):
            brd.locator('.tabs button').nth(k).click()
            # wrong 1: guess before sorting
            for j in range(m): tc().nth(j).click()
            print(f' tab{k} guess unsorted:', co()[:120])
            bo('Sort the packets').click(); windows(m, len(arr)); bo('Give out the best group').click()
            print(f'  -> tests:', T(), '|', co()[:200])
            # wrong 2: skip a window and a skipping group
            bo('Start over').click(); bo('Sort the packets').click()
            if m > 2:
                tc().nth(0).click(); [tc().nth(j).click() for j in range(2, m + 1)]; print('  skip group:', co()[:200])
            windows(m, len(arr), skip=len(arr) - m); bo('Give out the best group').click()
            print('  missed window -> tests:', T(), '|', co()[:220])
            # right
            bo('Start over').click(); bo('Hint').click(); print('  hint before sort:', co()[:100])
            bo('Sort the packets').click(); bo('Hint').click(); print('  outlined:', brd.locator('.cell.ba').count())
            windows(m, len(arr)); bo('Give out the best group').click()
            print('  right -> tests:', T(), '|', co()[:220])
        pg.screenshot(path=f'/tmp/shots/31_chal_{W}.png', full_page=True)
        print(' challenge tab ticked:', pg.locator('.steps').inner_text().replace('\n', ' | '), 'overflow', over())
        bo('Compare with a second problem →').click(); pg.wait_for_timeout(200)
        pg.get_by_role('button', name='Show answer').click()
        st = pg.locator('.board').first
        for _ in range(10):
            nx = st.get_by_role('button', name='Next step')
            if nx.is_disabled(): break
            nx.click()
        print(' kth end:', st.locator('.coach').inner_text(), '| tmp:', st.locator('.tmpbox').inner_text().replace('\n', ' '))
        print(' compare overflow', over()); pg.screenshot(path=f'/tmp/shots/31_compare_{W}.png', full_page=True)
        bo('Code').click(); pg.wait_for_timeout(200); print(' code first line:', pg.locator('.codebox pre').first.inner_text().split('\n')[0], 'overflow', over())
        pg.screenshot(path=f'/tmp/shots/31_code_{W}.png', full_page=True)
        bo('Quiz').click(); pg.wait_for_timeout(200)
        qs = pg.locator('.q'); print(' quiz items:', qs.count())
        qs.nth(0).locator('button.opt').first.click(); print(' q1 feedback:', qs.nth(0).locator('.msg').inner_text()[:120])
        print(' quiz overflow', over()); pg.screenshot(path=f'/tmp/shots/31_quiz_{W}.png', full_page=True)
        pg.goto(U + '3.1.1'); pg.wait_for_timeout(300); print(' try part links:', pg.locator('.pracrow').count(), 'overflow', over())
        pg.goto(U.replace('#/p/', '#/')); pg.wait_for_timeout(300); print(' home has 3.1.1:', pg.locator('a.part.sub', has_text='Try it: When sorting').count())
        print(' errors', errs)
    b.close()
