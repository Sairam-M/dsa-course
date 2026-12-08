"""Topic 4: 4.1 and 4.2 boards right and wrong, at 360 (Java) and 390 (Python). Run after python3 build.py. Screenshots in /tmp/shots."""
import os, itertools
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
        co = lambda br: br.locator('.coach').inner_text().replace('\n', ' ')
        pg.goto(U + '4.1'); pg.wait_for_timeout(400); bo(lang).first.click()
        print(f'== {W} {lang} 4.1 tabs:', pg.locator('.steps').inner_text().replace('\n', ' | '))
        br = B('Step 1: pairs')
        for k, (s, e) in enumerate([(3, 5), (1, 3), (4, 8)]):
            if k == 1: br.get_by_label('time 3', exact=True).click(); print('  wrong start:', co(br))
            br.get_by_label(f'time {s}', exact=True).click(); br.get_by_label(f'time {e}', exact=True).click()
        print('  draw:', co(br))
        br = B('Step 2: who is inside?'); br.get_by_role('button', name='B', exact=True).click(); br.get_by_role('button', name='Check who is inside at t = 3').click(); print('  inside wrong:', co(br))
        br.get_by_role('button', name='B', exact=True).click(); br.get_by_role('button', name='A', exact=True).click(); br.get_by_role('button', name='Check who is inside at t = 3').click(); print('  inside right:', co(br))
        lx = br.locator('.ivline').first.bounding_box(); ax = br.locator('.ivaxis b', has_text='3').first.bounding_box()
        print('  line x', round(lx['x'] + lx['width'] / 2), 'label 3 x', round(ax['x'] + ax['width'] / 2))
        br = B('Step 3: put the events in order')
        order = ['1 · B in', '3 · B out', '3 · A in', '4 · C in', '5 · A out', '8 · C out']
        for i, t in enumerate(order):
            if i == 1: br.locator('.chips').last.get_by_role('button', name='3 · A in').click(); print('  tie wrong:', co(br))
            br.locator('.chips').last.get_by_role('button', name=t).click()
            if i == 1: print('  tie right:', co(br))
        print('  events:', co(br))
        br = B('Step 4: events in code')
        def fill(br, picks):
            for i, t in enumerate(picks): br.locator('.chips').nth(i).get_by_role('button', name=t, exact=True).click()
            br.get_by_role('button', name='Run it', exact=True).click(); return co(br)
        sortw = {'Java': 'ev.sort((a, b) -> Integer.compare(a[0], b[0]));', 'Python': 'events.sort(key=lambda ev: ev[0])'}[lang]
        sortr = {'Java': 'ev.sort((a, b) -> a[0] != b[0] ? Integer.compare(a[0], b[0]) : Integer.compare(a[1], b[1]));', 'Python': 'events.sort()'}[lang]
        print('  build wrong:', fill(br, ['+1', '-1', sortw])); print('  build right:', fill(br, ['+1', '-1', sortr]))
        print('  learn overflow', over()); pg.screenshot(path=f'/tmp/shots/41_learn_{W}.png', full_page=True)
        bo('Challenge').click(); pg.wait_for_timeout(200); br = pg.locator('.board').first
        br.get_by_role('button', name='A (index 0)').click(); br.get_by_role('button', name='Check who is inside at t = 6').click(); print('  chal inside wrong:', co(br), '|', br.locator('.tests').inner_text().replace('\n', ' '))
        br.get_by_role('button', name='Start over').click(); br.get_by_role('button', name='A (index 0)').click(); br.get_by_role('button', name='C (index 2)').click(); br.get_by_role('button', name='Check who is inside at t = 6').click(); print('  chal inside right:', br.locator('.tests').inner_text().replace('\n', ' '))
        br.get_by_role('button', name='Event order').click()
        for t in ['2 · B in', '4 · C in', '4 · B out', '6 · A in', '6 · C out', '8 · A out', '9 · D in', '10 · D out']: br.locator('.chips').last.get_by_role('button', name=t).click()
        print('  chal events:', co(br), '|', br.locator('.tests').inner_text().replace('\n', ' '), '| ticks', pg.locator('.steps').inner_text().replace('\n', ' '))
        print('  chal overflow', over()); pg.screenshot(path=f'/tmp/shots/41_chal_{W}.png', full_page=True)
        bo('Quiz').click(); print('  quiz overflow', over()); pg.screenshot(path=f'/tmp/shots/41_quiz_{W}.png', full_page=True)
        # 4.2
        pg.goto(U + '4.2'); pg.wait_for_timeout(400)
        print(f'== 4.2 tabs:', pg.locator('.steps').inner_text().replace('\n', ' | '))
        br = B('Step 1: merge by hand')
        br.locator('[data-iv="8,10"]').click(); br.locator('[data-iv="1,3"]').click(); print('  no-overlap tap:', co(br))
        br.get_by_role('button', name='No two overlap now').click(); print('  early done:', co(br))
        for a_, b_ in [('1,3', '2,6'), ('15,18', '17,20')]: br.locator(f'[data-iv="{a_}"]').click(); br.locator(f'[data-iv="{b_}"]').click(); print('  merge:', co(br))
        br.get_by_role('button', name='No two overlap now').click(); print('  hand done:', co(br))
        br = B('Step 2: one walk')
        S = sorted([[9, 12], [1, 4], [4, 7], [13, 15], [2, 3], [10, 11]]); cur = S[0][:]
        for i, x in enumerate(S[1:]):
            m = x[0] <= cur[1]
            if i == 1: br.get_by_role('button', name='Start a new one' if m else 'Merge into it').click(); print('  walk wrong:', co(br))
            br.get_by_role('button', name='Merge into it' if m else 'Start a new one').click(); print('  walk:', co(br)[:160])
            cur = [cur[0], max(cur[1], x[1])] if m else x[:]
        br = B('Step 3: your decisions in code')
        W1 = {'Java': ['last[1] <= iv[0]', 'Math.max(last[1], iv[1])'], 'Python': ['merged[-1][1] < iv[0]', 'iv[1]']}[lang]
        R1 = {'Java': ['last[1] < iv[0]', 'Math.max(last[1], iv[1])'], 'Python': ['merged[-1][1] < iv[0]', 'max(merged[-1][1], iv[1])']}[lang]
        print('  mbuild wrong:', fill(br, W1)); print('  mbuild right:', fill(br, R1))
        br = B('Step 4: find the peak'); br.locator('.chips button').nth(4).click(); print('  peak wrong:', co(br)); br.locator('.chips button').nth(2).click(); print('  peak right:', co(br))
        print('  learn overflow', over()); pg.screenshot(path=f'/tmp/shots/42_learn_{W}.png', full_page=True)
        bo('Challenge').click(); pg.wait_for_timeout(200); br = pg.locator('.board').first
        br.get_by_role('button', name='Clash found').click(); print('  eyeball clash:', co(br)); br.get_by_role('button', name='Start over').click()
        for i in range(3): br.locator('.chips button').nth(i).click()
        print('  unsorted:', co(br)); br.get_by_role('button', name='Start over').click()
        br.get_by_role('button', name='length').click(); print('  len:', co(br))
        for i in range(7): br.locator('.chips button').nth(i).click()
        br.get_by_role('button', name='No clash').click(); print('  len verdict:', co(br))
        br.get_by_role('button', name='Start over').click(); br.get_by_role('button', name='start', exact=True).click()
        ch = br.locator('.chips button')
        for i in range(ch.count()):
            ch.nth(i).click(); print('   check:', co(br))
            if 'clash:' in co(br): break
        br.get_by_role('button', name='Clash found').click(); print('  verdict:', br.locator('.tests').inner_text().replace('\n', ' '), '|', co(br))
        br.get_by_role('button', name='Another day').click(); br.get_by_role('button', name='end', exact=True).click(); br.locator('.chips button').first.click(); br.get_by_role('button', name='No clash').click(); print('  early no:', co(br))
        br.get_by_role('button', name='Start over').click(); br.get_by_role('button', name='start', exact=True).click()
        for i in range(7): br.locator('.chips button').nth(0 if False else i).click()
        br.get_by_role('button', name='No clash').click(); print('  no clash:', br.locator('.tests').inner_text().replace('\n', ' '), '|', co(br))
        print('  ticks', pg.locator('.steps').inner_text().replace('\n', ' '), 'overflow', over()); pg.screenshot(path=f'/tmp/shots/42_chal_{W}.png', full_page=True)
        bo('Code').click(); print('  code overflow', over()); bo('Quiz').click(); print('  quiz overflow', over())
        pg.goto(U + '4.2.1'); pg.wait_for_timeout(300); print('  try rows', pg.locator('.pracrow').count(), over())
        print(' errors:', errs)
