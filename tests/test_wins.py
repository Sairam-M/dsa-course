"""Celebrations and today's plan (Sairam, 9 Dec). Run after python3 build.py."""
import os, json
from playwright.sync_api import sync_playwright
U = 'file://' + os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'dist')) + '/index.html#/'
S = '/tmp/shots/'; os.makedirs(S, exist_ok=True)
K = 'dsa-m1s1-v1'
def setmem(pg, m): pg.evaluate(f"m=>localStorage.setItem('{K}',JSON.stringify(m))", m)
def getmem(pg): return pg.evaluate(f"()=>JSON.parse(localStorage.getItem('{K}'))")
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/opt/pw-browsers/chromium')
    for W, theme, rm in ((360, 'light', 'no-preference'), (390, 'dark', 'no-preference'), (360, 'dark', 'reduce')):
        tag = f'{W}_{theme}_{rm}'
        c = b.new_context(viewport={'width': W, 'height': 780}, color_scheme=theme, reduced_motion=rm); pg = c.new_page(); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: m.type == 'error' and errs.append(m.text))
        over = lambda: pg.evaluate('document.documentElement.scrollWidth > window.innerWidth')
        # Existing progress before this release: seeded silently, no celebration on load
        pg.goto(U + 's/1'); setmem(pg, {'q': {}, 'sd': {'1.1:learn': 1, '1.1:challenge': 1}}); pg.reload(); pg.wait_for_timeout(500)
        print(tag, 'pill on load (want 0):', pg.locator('.winpill').count(), '| won.parts', getmem(pg)['won']['parts'])
        # Empty plan card, suggest 3
        pg.get_by_role('button', name='Suggest 3').click(); pg.wait_for_timeout(200)
        print('  plan:', getmem(pg)['plan']['ids'], '| overflow', over())
        pg.screenshot(path=S + f'wins_plan_{tag}.png'); pg.evaluate("()=>{setPlan(['1.2']);home()}"); pg.screenshot(path=S + f'wins_plan1_{tag}.png'); pg.evaluate("()=>{setPlan(suggest3());home()}")
        # Finish 1.2 Learn + Challenge -> pill with plan count
        pg.goto(U + 'p/1.2'); pg.wait_for_timeout(300)
        pg.evaluate("()=>{markStep('1.2','learn');markStep('1.2','challenge')}"); pg.wait_for_timeout(700)
        print('  pill:', pg.locator('.winpill').inner_text().replace('\n', ' | ') if pg.locator('.winpill').count() else None, '| overflow', over())
        pg.screenshot(path=S + f'wins_pill_{tag}.png')
        # Back home: the 1.2 row strikes, dot pops
        pg.goto(U + 's/1'); pg.wait_for_timeout(1400)
        print('  plan items:', [x.replace('\n', ' ') for x in pg.locator('.pitem').all_inner_texts()], '| done classes', pg.locator('.pitem.done').count())
        pg.screenshot(path=S + f'wins_struck_{tag}.png')
        # Finish the other two -> day done
        ids = getmem(pg)['plan']['ids']
        for pid in ids:
            pg.evaluate(f"()=>{{markStep('{pid}','learn');markStep('{pid}','challenge')}}")
        pg.wait_for_timeout(600)
        print('  last pill:', pg.locator('.winpill').inner_text().replace('\n', ' | ') if pg.locator('.winpill').count() else None)
        pg.goto(U + 'p/1.1'); pg.goto(U + 's/1'); pg.wait_for_timeout(2200)
        print('  day done:', pg.locator('.dayd').inner_text() if pg.locator('.dayd').count() else None)
        pg.screenshot(path=S + f'wins_daydone_{tag}.png')
        # Pick mode
        pg.get_by_role('button', name='Plan more').click(); pg.get_by_role('button', name='+ Add a part').first.click(); pg.wait_for_timeout(200)
        pg.locator('button.part.pick', has_text='Order of growth').count()
        pg.locator('button.part.pick', has_text='Space complexity').click(); pg.locator('button.part.pick', has_text='Array basics').click()
        pg.wait_for_timeout(200); print('  picked:', getmem(pg)['plan']['ids'], '| bar', pg.locator('.pickbar').inner_text().replace('\n', ' '), '| overflow', over())
        pg.screenshot(path=S + f'wins_pick_{tag}.png')
        pg.locator('.pickbar button').click(); pg.wait_for_timeout(200)
        # Module page shows the plan
        pg.goto(U + 'm/1'); pg.wait_for_timeout(300); print('  module plan items:', pg.locator('.pitem').count())
        # Segment checkpoint: answer every S.q item
        pg.goto(U + 'p/S.q'); pg.wait_for_timeout(300)
        n = pg.evaluate("()=>{const it=items(byId['S.q']);it.slice(0,-1).forEach(i=>mem.q[i.id]='ok');save();return it.length}")
        pg.evaluate("()=>{const it=items(byId['S.q']);mem.q[it[it.length-1].id]='ok';save()}"); pg.wait_for_timeout(500)
        print('  seg card:', pg.locator('.wincard').inner_text().replace('\n', ' | ') if pg.locator('.wincard').count() else None)
        pg.screenshot(path=S + f'wins_seg_{tag}.png')
        pg.keyboard.press('Escape'); print('  closed:', pg.locator('.winov').count() == 0)
        # Random practice set: tick both
        pg.goto(U + 'rp/1/s1'); pg.wait_for_timeout(300)
        cbs = pg.locator('.rp label.tried input[type=checkbox]'); cbs.nth(0).check(); pg.wait_for_timeout(200)
        print('  after 1 of 2 (want no badge):', pg.locator('.wincard').count()); cbs.nth(2).check(); pg.wait_for_timeout(700)
        print('  badge:', pg.locator('.wincard').inner_text().replace('\n', ' | ') if pg.locator('.wincard').count() else None, '| overflow', over())
        pg.screenshot(path=S + f'wins_badge_{tag}.png')
        pg.get_by_role('button', name='Close').click()
        cbs.nth(2).uncheck(); cbs.nth(2).check(); pg.wait_for_timeout(400); print('  badge again after re-tick (want 0):', pg.locator('.wincard').count())
        pg.goto(U + 'wins'); pg.wait_for_timeout(200); pg.get_by_role('button', name='Module done').click(); pg.wait_for_timeout(600)
        pg.screenshot(path=S + f'wins_module_{tag}.png')
        print('  errors:', errs); c.close()
    b.close()
