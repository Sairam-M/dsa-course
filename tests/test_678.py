"""6.1, 7.1, 8.1 boards right and wrong, at 360 (Java) and 390 (Python). Run after python3 build.py. Screenshots in /tmp/shots."""
import os, re
from playwright.sync_api import sync_playwright
U = 'file://' + os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'dist')) + '/index.html#/p/'
os.makedirs('/tmp/shots', exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/opt/pw-browsers/chromium')
    for W, lang in ((360, 'Java'), (390, 'Python')):
        pg = b.new_page(viewport={'width': W, 'height': 800}); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: m.type == 'error' and errs.append(m.text))
        over = lambda: pg.evaluate('document.documentElement.scrollWidth > window.innerWidth')
        B = lambda t: pg.locator('.board').filter(has_text=t)
        co = lambda br: br.locator('.coach').last.inner_text().replace('\n', ' ')
        btn = lambda br, t: br.get_by_role('button', name=t, exact=True)
        tests = lambda br: ' '.join(x.inner_text()[0] for x in br.locator('.tests li').all())
        def fill(br, opts):
            for o in opts: btn(br, o).first.click()
            btn(br, 'Run it').click(); return co(br)
        def homes(br, base, wrong=False):
            for _ in range(40):
                cs = br.locator('.cells button'); n = cs.count()
                sel = [k for k in range(n) if 'sel' in (cs.nth(k).get_attribute('class') or '')]
                if not sel: return
                i = sel[0]; v = int(re.sub(r'\D', '', cs.nth(i).inner_text().split('\n')[-2] if '\n' in cs.nth(i).inner_text() else cs.nth(i).inner_text()))
                if v - base == i or (wrong and _ == 0): br.locator('.row .btn').first.click()
                else: cs.nth(v - base).click()
        def cellval(c):
            t = [x for x in c.inner_text().split('\n') if x.strip()]
            return int(t[1] if len(t) == 3 else t[0]) if len(t) < 3 else int(t[1])
        def rw(br, wrong=False):
            for k in range(30):
                acts = br.locator('.rwacts .btn')
                if acts.count() == 0: return
                cs = br.locator('.cells .cell'); sel = [j for j in range(cs.count()) if 'sel' in cs.nth(j).get_attribute('class')]
                v = int([x for x in cs.nth(sel[0]).inner_text().split('\n') if x.strip()][-2])
                if acts.count() == 2: idx = 1 if (v == 0 if 'not zero' in br.inner_text() or 'non-zero' in br.inner_text() else v % 2) else 0
                else: idx = {0: 0, 1: 1, 2: 2}[v]; idx = 3 if wrong and v == 2 else idx
                acts.nth(idx).click()
        def water(br, chal=False, wrong=False):
            for k in range(30):
                if br.get_by_role('button', name='Move L →').count() == 0: return
                hs = [int(x.inner_text()) for x in br.locator('.wcol i b').all()]
                labs = [x.inner_text() for x in br.locator('.wcol small').all()]
                L, R = labs.index('L'), labs.index('R')
                if chal:
                    m = re.search(r'Saved best: (\w+)', br.inner_text()).group(1); cur = (R - L) * min(hs[L], hs[R])
                    if m == 'none' or cur > int(m): btn(br, 'Save as best').click()
                left = hs[L] < hs[R]
                if wrong and k == 0: left = not left
                btn(br, 'Move L →' if left else '← Move R').click()
                if wrong and k == 0: print('    first wrong move:', co(br))
        # ---------- 6.1 ----------
        pg.goto(U + '6.1'); pg.wait_for_timeout(400); btn(pg, lang).first.click()
        print(f'== {W} {lang} 6.1 tabs:', pg.locator('.steps').inner_text().replace('\n', ' | '))
        br = B('Step 1: only 0, 1 and 2'); ins = br.locator('input')
        for k, v in enumerate((3, 3, 3)): ins.nth(k).fill(str(v))
        btn(br, 'Write them back').click(); print('  count wrong:', co(br))
        ins.nth(1).fill('4'); btn(br, 'Write them back').click(); print('  count right:', co(br))
        br = B('Step 2: send each value home'); cs = br.locator('.cells button')
        cs.nth(4).click(); print('  home wrong:', co(br))
        btn(br, 'It is home: move i on →').click(); print('  next wrong:', co(br))
        homes(br, 1); print('  home done:', co(br))
        br = B('Step 3: your moves'); print('  build wrong:', fill(br, ['a[i]', 'pass  # stay at i' if lang == 'Python' else '// stay at i']))
        print('  build wrong2:', fill(br, ['a[i] - 1', 'i += 1' if lang == 'Python' else 'i++;']))
        print('  build right:', fill(br, ['a[i] - 1', 'pass  # stay at i' if lang == 'Python' else '// stay at i']))
        br = B('Step 4: which trick fits?')
        for k, o in enumerate(['Send each value home', 'Send each value home', 'Count and replace', 'General sort', 'Count and replace']):
            br.locator('.clsit').nth(k).get_by_role('button', name=o).click()
        print('  classify:', br.locator('.clsit .coach').first.inner_text(), '|', br.locator('.clsit').nth(2).locator('.coach').inner_text())
        for k, o in enumerate(['Count and replace', 'Send each value home', 'General sort', 'General sort', 'Count and replace']):
            x = br.locator('.clsit').nth(k).get_by_role('button', name=o)
            if x.is_enabled(): x.click()
        print('  classify score:', br.locator('p.small.muted').last.inner_text())
        print('  learn overflow', over()); pg.screenshot(path=f'/tmp/shots/61_learn_{W}.png', full_page=True)
        btn(pg, 'Challenge').click(); pg.wait_for_timeout(200); br = pg.locator('.board').first
        br.locator('.cells button').nth(2).click(); print('  chal wasted swap:', co(br)); homes(br, 0); print('  chal wrong:', tests(br), co(br))
        btn(br, 'Start over').click(); homes(br, 0); print('  chal tab1:', tests(br), co(br))
        btn(br, 'Roll numbers 21 to 27').click(); homes(br, 21); print('  chal tab2:', tests(br), co(br), '| overflow', over())
        pg.screenshot(path=f'/tmp/shots/61_chal_{W}.png', full_page=True)
        btn(pg, 'Code').click(); pg.wait_for_timeout(200); print('  code overflow', over())
        # ---------- 7.1 ----------
        pg.goto(U + '7.1'); pg.wait_for_timeout(400)
        print(f'== 7.1 tabs:', pg.locator('.steps').inner_text().replace('\n', ' | '))
        br = B('Step 1: read and write pointers'); a = br.locator('.rwacts .btn')
        a.nth(0).click(); print('  rw wrong:', co(br))
        rw(br); print('  rw done:', co(br))
        br = B('Step 2: your two moves'); print('  build wrong:', fill(br, ['a[w] != 0', 'w += 1' if lang == 'Python' else 'w++;']))
        print('  build right:', fill(br, ['a[r] != 0', 'w += 1' if lang == 'Python' else 'w++;']))
        br = B('Step 3: three groups')
        for k in range(3):
            cs = br.locator('.cells .cell'); sel = [j for j in range(cs.count()) if 'sel' in cs.nth(j).get_attribute('class')]
            v = int([x for x in cs.nth(sel[0]).inner_text().split('\n') if x.strip()][-2])
            if v == 2: br.locator('.rwacts .btn').nth(3).click(); print('  3way trap:', co(br)); break
            br.locator('.rwacts .btn').nth(v).click()
        rw(br); print('  3way done:', co(br))
        print('  learn overflow', over()); pg.screenshot(path=f'/tmp/shots/71_learn_{W}.png', full_page=True)
        btn(pg, 'Challenge').click(); pg.wait_for_timeout(200); br = pg.locator('.board').first
        rw(br); print('  chal evens:', tests(br), co(br))
        btn(br, '0s, 1s and 2s').click(); rw(br, wrong=True); print('  chal 3 wrong:', tests(br), co(br))
        btn(br, 'Start over').click(); rw(br); print('  chal 3 right:', tests(br), co(br), '| overflow', over())
        pg.screenshot(path=f'/tmp/shots/71_chal_{W}.png', full_page=True)
        # ---------- 8.1 ----------
        pg.goto(U + '8.1'); pg.wait_for_timeout(400)
        br = B('Step 1: try some pairs'); cols = br.locator('.wcol')
        for x, y in ((0, 5), (1, 5), (1, 3)): cols.nth(x).click(); cols.nth(y).click()
        print('  toy:', co(br), '|', br.locator('p.small.muted').inner_text())
        br = B('Step 2: drop the shorter wall'); water(br, wrong=True); print('  walk blocked:', co(br))
        water(br); print('  walk done:', co(br))
        br = B('Step 3: your rule'); print('  build wrong:', fill(br, ['(r - l)', 'h[l] > h[r]']))
        print('  build right:', fill(br, ['(r - l)', 'h[l] < h[r]']))
        print('  learn overflow', over()); pg.screenshot(path=f'/tmp/shots/81_learn_{W}.png', full_page=True)
        btn(pg, 'Challenge').click(); pg.wait_for_timeout(200); br = pg.locator('.board').first
        water(br, chal=True, wrong=True); print('  chal wrong:', tests(br), co(br))
        btn(br, 'Start over').click(); water(br, chal=True); print('  chal tab1:', tests(br), co(br))
        btn(br, 'Tall walls inside').click(); water(br, chal=True); print('  chal tab2:', tests(br), co(br), '| overflow', over())
        pg.screenshot(path=f'/tmp/shots/81_chal_{W}.png', full_page=True)
        for t in ('6.1.1', '7.1.1', '8.1.1'):
            pg.goto(U + t); pg.wait_for_timeout(300); print(' ', t, pg.locator('h2').inner_text(), '| links', pg.locator('.prac a, a.prac, .prac li').count(), '| overflow', over())
        pg.goto(U[:-2]); pg.wait_for_timeout(300); print('  home overflow', over())
        print(' errors:', errs)
