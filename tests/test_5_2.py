"""5.2 boards right and wrong, at 360 (Java) and 390 (Python). Run after python3 build.py. Screenshots in /tmp/shots."""
import os
from playwright.sync_api import sync_playwright
U = 'file://' + os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'dist')) + '/index.html#/p/'
os.makedirs('/tmp/shots', exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/opt/pw-browsers/chromium')
    for W, lang in ((360, 'Java'), (390, 'Python')):
        pg = b.new_page(viewport={'width': W, 'height': 800}); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: m.type == 'error' and errs.append(m.text))
        bo = lambda t: pg.get_by_role('button', name=t, exact=True)
        over = lambda: pg.evaluate('document.documentElement.scrollWidth > window.innerWidth')
        B = lambda t: pg.locator('.board').filter(has_text=t)
        co = lambda br: br.locator('.coach').first.inner_text().replace('\n', ' ')
        pg.goto(U + '5.2'); pg.wait_for_timeout(400); bo(lang).first.click()
        print(f'== {W} {lang} tabs:', pg.locator('.steps').inner_text().replace('\n', ' | '))
        br = B('Step 1: find it by hand'); cells = br.locator('.cells button')
        for k in (0, 1, 2): cells.nth(k).click()
        print('  pick wrong:', co(br))
        for k in (0, 1, 5): cells.nth(k).click()
        print('  pick right:', co(br))
        br = B('Step 2: fix one')
        br.get_by_role('button', name='← Move R').click(); print('  walk blocked:', co(br))
        for _ in range(4): br.get_by_role('button', name='Move L →').click()
        print('  after pass 1:', co(br), '|', br.locator('p.small.muted').first.inner_text())
        br.get_by_role('button', name='Found it').click(); print('  found early:', co(br))
        for _ in range(2): br.get_by_role('button', name='Move L →').click()
        br.get_by_role('button', name='Found it').click(); print('  found:', co(br))
        br = B('Step 3: your two decisions')
        def fill(br, opts):
            for o in opts: br.get_by_role('button', name=o, exact=True).first.click()
            br.get_by_role('button', name='Run it').click(); return co(br)
        print('  build wrong:', fill(br, ['0', 'target - a[i]']))
        print('  build wrong2:', fill(br, ['i + 1', 'target']))
        print('  build right:', fill(br, ['i + 1', 'target - a[i]']))
        print('  learn overflow', over()); pg.screenshot(path=f'/tmp/shots/52_learn_{W}.png', full_page=True)
        bo('Challenge').click(); pg.wait_for_timeout(200); br = pg.locator('.board').first
        A = lambda t: br.get_by_role('button', name=t, exact=True).click()
        # wrong run: move wrong way, record repeat, play the dup
        A('← Move R'); print('  chal unjust:', co(br))
        A('Start over')
        seq = ['Move L →'] * 4 + ['Record triplet', 'Move L →', '← Move R', 'Record triplet', 'Move L →', 'Skip this fixed number', '← Move R']
        for t in seq: A(t)
        print('  chal right:', br.locator('.tests').inner_text().replace('\n', ' '), '|', co(br))
        br.get_by_role('button', name='More repeats').click()
        seq2 = ['Record triplet', 'Move L →', 'Record triplet']
        for t in seq2: A(t)
        print('  repeat:', co(br)); A('Start over')
        seq2 = ['Record triplet', 'Move L →', 'Move L →', '← Move R', '← Move R', '← Move R', 'Skip this fixed number']
        for t in seq2: A(t)
        print('  tab2 right:', br.locator('.tests').inner_text().replace('\n', ' '), '|', co(br))
        print('  ticks', pg.locator('.steps').inner_text().replace('\n', ' '), 'overflow', over()); pg.screenshot(path=f'/tmp/shots/52_chal_{W}.png', full_page=True)
        bo('Code').click(); print('  code overflow', over()); bo('Quiz').click(); print('  quiz overflow', over())
        pg.goto(U + '5.2.1'); pg.wait_for_timeout(300); print('  try rows', pg.locator('.pracrow').count(), over())
        print(' errors:', errs)
