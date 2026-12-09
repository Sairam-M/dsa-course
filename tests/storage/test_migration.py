"""Storage change tests 6 to 11 and the rollback check (guide/STORAGE_CHANGE_LOG.md).
A real save is made by playing the OLD build, then loaded by the NEW build; what the learner sees must match.
Usage: python3 tests/storage/test_migration.py OLD_DOCS_DIR NEW_DOCS_DIR
  OLD_DOCS_DIR  docs/ of the commit before the change (git worktree or a copy); NEW_DOCS_DIR  docs/ after build.py"""
import sys, os, json, shutil, subprocess, tempfile, time
from playwright.sync_api import sync_playwright
old_dir, new_dir = sys.argv[1], sys.argv[2]
www = tempfile.mkdtemp(); shutil.copytree(old_dir, www + '/old'); shutil.copytree(new_dir, www + '/new')
# test 10 build: the new build with an extra card added at the front of the deck (also a reorder)
h = open(www + '/new/index.html').read(); tag = '"cards": [{"id": "r01"'; assert h.count(tag) == 1
os.makedirs(www + '/new10'); open(www + '/new10/index.html', 'w').write(h.replace(tag, '"cards": [{"id": "r29", "part": "1.1", "front": "NEW CARD", "back": "x"}, {"id": "r01"'))
srv = subprocess.Popen([sys.executable, '-m', 'http.server', '8765', '-d', www], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(1)
U = 'http://localhost:8765/'; KEY = 'dsa-m1s1-v1'; FK = 'dsa-flash-m1s1-v2'
fails = []
def check(name, ok, info=''):
    print(('PASS ' if ok else 'FAIL ') + name + (('  ' + str(info)[:300]) if info and not ok else ''))
    if not ok: fails.append(name)
def go(pg, build, route, wait=350): pg.goto(U + build + '/index.html#/' + route); pg.wait_for_timeout(wait)
def mem(pg): return json.loads(pg.evaluate(f'localStorage.getItem("{KEY}")') or 'null')
def store(pg): return pg.evaluate('JSON.stringify(Object.fromEntries(Object.keys(localStorage).sort().map(k=>[k,localStorage.getItem(k)])))')
def card(pg): return pg.locator('.fprog').inner_text().replace('\n', ' ') + ' | ' + pg.locator('.face.front .ftext').inner_text()
VIEWS = ['m/1', 's/1', 'p/1.q', 'p/S.q', 'revise', 'p/2.1', 'p/2.3.1', 'rp/1/s1', 'p/S.r']
def view(pg, build):
    out = {}
    for r in VIEWS:
        go(pg, build, r, 500)
        t = pg.locator('#app').inner_text()
        boxes = pg.evaluate('[...document.querySelectorAll("#app input[type=checkbox]")].map(x=>x.checked)')
        tas = pg.evaluate('[...document.querySelectorAll("#app textarea:not(.copybox)")].map(x=>x.value)')
        langs = pg.evaluate('[...document.querySelectorAll(".langbar button.on, .tabs button.on")].map(x=>x.textContent)')
        undo = pg.get_by_role('button', name='↶ Undo last card').is_enabled() if r == 'p/S.r' else None
        out[r] = {'text': t, 'boxes': boxes, 'notes': tas, 'on': langs, 'undo': undo}
    return out
def no_celebration(pg): return pg.evaluate('!document.querySelector(".winpill, .confetti, .wincard")')
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/opt/pw-browsers/chromium')
    def fresh():
        c = b.new_context(viewport={'width': 360, 'height': 800}); pg = c.new_page(); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: m.type == 'error' and '404' not in m.text and errs.append(m.text))
        pg.on('dialog', lambda d: d.accept()); return c, pg, errs
    def recap(pg, n, nots=(), undo=False):
        for k in range(n):
            pg.locator('.fcard').click(); pg.wait_for_timeout(40)
            pg.get_by_role('button', name='✗ Not yet' if k in nots else '✓ Knew it', exact=True).click(); pg.wait_for_timeout(300)
        if undo: pg.get_by_role('button', name='↶ Undo last card').click(); pg.wait_for_timeout(100)
    # ---------- test 6: a realistic save made on the old build ----------
    c, pg, errs = fresh()
    go(pg, 'old', 's/1'); pg.locator('.langbar button', has_text='Java').first.click(); pg.wait_for_timeout(200)
    check('6pre language picked', (mem(pg) or {}).get('lang') == 'java', mem(pg))
    go(pg, 'old', 'p/1.q')
    for k, q in enumerate(pg.locator('.q').all()): q.locator('button.opt').nth(k % 2).click(); pg.wait_for_timeout(30)
    go(pg, 'old', 'p/S.q')
    for k in range(4): pg.locator('.q').nth(k).locator('button.opt').nth((k + 1) % 2).click(); pg.wait_for_timeout(30)
    go(pg, 'old', 'p/2.1'); pg.mouse.wheel(0, 30000); pg.wait_for_timeout(900)
    go(pg, 'old', 'p/2.3.1'); boxes = pg.locator('input[type=checkbox]'); boxes.nth(0).check(); boxes.nth(1).check(); pg.wait_for_timeout(200)
    go(pg, 'old', 'rp/1/s1'); pg.locator('textarea').first.fill('Two pointers from both ends; stuck on the empty case.'); pg.locator('.rp input[type=checkbox]').first.check(); pg.wait_for_timeout(200)
    go(pg, 'old', 's/1'); pg.get_by_role('button', name='Suggest 3').click(); pg.wait_for_timeout(300)
    go(pg, 'old', 'p/S.r'); recap(pg, 10, nots=(3, 7), undo=True)
    old_mem = mem(pg); old_store = store(pg); deck_before = card(pg)
    check('6a old save has the deck in its own key', FK in json.loads(old_store), list(json.loads(old_store)))
    old_view = view(pg, 'old')
    go(pg, 'new', 's/1', 800)
    check('6b no celebration on first load of the new build', no_celebration(pg))
    new_view = view(pg, 'new')
    for r in VIEWS: check('6c same view: ' + r, old_view[r] == new_view[r], (old_view[r], new_view[r]))
    check('6d no console errors', not errs, errs)
    # ---------- test 7: migration result ----------
    m = mem(pg)
    check('7a version is 2', m.get('v') == 2, m.get('v'))
    def subset(a, bb): return all(k in bb and (subset(v, bb[k]) if isinstance(v, dict) else v == bb[k]) for k, v in a.items())
    old_no_won = {k: v for k, v in old_mem.items() if k != 'won'}
    check('7b every old answer and tick kept', subset(old_no_won, m), [k for k in old_mem if k not in m])
    check('7b2 celebrations already shown unchanged', m.get('won', {}).get('parts') == old_mem.get('won', {}).get('parts'))
    d = m.get('deck', {}).get('m1s1-v2'); of = json.loads(json.loads(old_store)[FK])
    check('7c deck saved by card id', d and d['q'][:28] == ['r%02d' % (i + 1) for i in of['q'][:28]] and d['pos'] == of['pos'] and sorted(d['miss']) == sorted('r%02d' % (i + 1) for i in of['miss']), d)
    check('7d old deck key kept for rollback', FK in json.loads(store(pg)))
    # ---------- test 8: runs once ----------
    s1 = store(pg); pg.reload(); pg.wait_for_timeout(400); s2 = store(pg); pg.reload(); pg.wait_for_timeout(400); s3 = store(pg)
    check('8 reload twice: storage identical', s1 == s2 == s3)
    # deck keeps working on the new build: one more card, then reload
    go(pg, 'new', 'p/S.r'); check('8b new build shows the same deck card', card(pg) == deck_before, (card(pg), deck_before))
    recap(pg, 1); after1 = card(pg); go(pg, 'new', 's/1'); go(pg, 'new', 'p/S.r'); check('8c deck place saved in the new format', card(pg) == after1)
    pg.get_by_role('button', name='↶ Undo last card').click(); pg.wait_for_timeout(100); check('8d undo works after a reload', card(pg) == deck_before)
    new_store = store(pg); new_mem = mem(pg)
    # ---------- rollback: the new save read by the old build ----------
    go(pg, 'old', 's/1', 600); rb = view(pg, 'old')
    for r in ('s/1', 'p/1.q', 'revise', 'rp/1/s1', 'p/2.3.1'): check('R same view on the old build: ' + r, rb[r] == new_view[r])
    c.close()
    # ---------- test 10: a new card added at the front of the deck ----------
    c, pg, errs = fresh()
    go(pg, 'new', 's/1'); pg.evaluate(f'localStorage.setItem("{KEY}", {json.dumps(json.dumps(new_mem))})')
    go(pg, 'new10', 'p/S.r'); cur = card(pg)
    check('10a place kept when a card is added', cur.split(' | ')[1] == deck_before.split(' | ')[1] and '/ 29' in cur, (cur, deck_before))
    seen = []
    while '/ 29' in card(pg): seen.append(card(pg).split(' | ')[1]); recap(pg, 1)
    check('10b new card comes at the end of the first pass', seen[-1] == 'NEW CARD' and seen.count('NEW CARD') == 1, seen[-3:])
    check('10c no errors', not errs, errs); c.close()
    # ---------- test 9: edge saves ----------
    c, pg, errs = fresh(); go(pg, 'new', 's/1'); go(pg, 'new', 'p/1.q'); pg.locator('.q').first.locator('button.opt').first.click(); pg.wait_for_timeout(100)
    m = mem(pg); check('9a empty browser starts fresh at v2', m['v'] == 2 and len(m['q']) == 1 and not errs, (m, errs)); c.close()
    c, pg, errs = fresh(); go(pg, 'new', 's/1'); pg.evaluate(f'localStorage.setItem("{KEY}","{{broken")'); go(pg, 'new', 's/1'); pg.reload(); pg.wait_for_timeout(400)
    check('9b broken save: page works, old text kept aside', pg.locator('h1').count() == 1 and pg.evaluate(f'localStorage.getItem("{KEY}-broken")') == '{broken' and not errs, errs); c.close()
    c, pg, errs = fresh(); go(pg, 'new', 's/1'); pg.evaluate(f'localStorage.setItem("{KEY}", JSON.stringify({{q:{{"1.1-0":"ok"}},lang:"cpp"}}))'); pg.reload(); pg.wait_for_timeout(400)
    m = mem(pg); check('9c save with no deck migrates', m['v'] == 2 and m['q'] == {'1.1-0': 'ok'} and 'deck' not in m and not errs, m); c.close()
    c, pg, errs = fresh(); go(pg, 'old', 'p/S.r'); recap(pg, 28); txt = pg.locator('.board').inner_text(); go(pg, 'new', 'p/S.r')
    check('9d finished deck stays on its end screen', 'knew it the first time' in txt and pg.locator('.board').inner_text() == txt and not errs); c.close()
    c, pg, errs = fresh(); go(pg, 'new', 's/1'); fut = json.dumps({'v': 3, 'q': {'1.1-0': 'ok'}, 'cloud': {'user': 'x'}})
    pg.evaluate(f'localStorage.setItem("{KEY}", {json.dumps(fut)})'); pg.reload(); go(pg, 'new', 'p/1.q'); pg.locator('.q').first.locator('button.opt').first.click(); pg.wait_for_timeout(200)
    check('9e newer-version save is never overwritten', pg.evaluate(f'localStorage.getItem("{KEY}")') == fut and not errs, errs); c.close()
    # ---------- test 11: reset progress ----------
    c, pg, errs = fresh(); go(pg, 'new', 's/1'); pg.evaluate(f'localStorage.setItem("{KEY}", {json.dumps(json.dumps(new_mem))}); localStorage.setItem("{FK}", {json.dumps(json.loads(new_store)[FK])})')
    pg.reload(); pg.wait_for_timeout(300); check('11pre saved progress shows before reset', 'Revise' in pg.locator('#app').inner_text()); pg.get_by_role('button', name='Reset progress').click(); pg.wait_for_timeout(300)
    m = mem(pg); check('11 reset clears answers, ticks and deck, keeps language', not m['q'] and 'deck' not in m and 'tried' not in m and m['lang'] == new_mem['lang'] and m['v'] == 2 and FK not in json.loads(store(pg)), m)
    go(pg, 'new', 'p/S.r'); check('11b deck starts at card 1 after reset', card(pg).startswith('1 / 28')); c.close()
    b.close()
srv.terminate()
print('\n%d failed' % len(fails) if fails else '\nall passed')
sys.exit(1 if fails else 0)
