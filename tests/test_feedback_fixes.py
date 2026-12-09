from playwright.sync_api import sync_playwright
import os
U='file://' + os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'dist')) + '/index.html#/p/'
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page(viewport={'width':360,'height':800})
  errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
  bo=lambda t:pg.get_by_role('button',name=t,exact=True)
  T=lambda:pg.locator('.tests:visible').last.inner_text().replace('\n',' ')
  co=lambda:pg.locator('.coach:visible').last.inner_text()[:150]
  # step tick only when reaching the end
  pg.goto(U+'2.2');pg.wait_for_timeout(600);print('tabs on open:',pg.locator('.steps').inner_text().replace('\n',' '))
  pg.mouse.wheel(0,20000);pg.wait_for_timeout(900);print('tabs after scroll:',pg.locator('.steps').inner_text().replace('\n',' '))
  # 5.1 wrong-direction move
  pg.goto(U+'5.1');pg.wait_for_timeout(400);bo('Challenge').click();pg.wait_for_timeout(200)
  sk=pg.get_by_role('button',name='Skip and just play')
  if sk.count(): sk.first.click()
  print('5.1 sum:',pg.locator('.board p code').first.inner_text())
  pg.get_by_role('button',name='Throw away right number (← move R)').click();print(' wrong-dir coach:',co())
  # play to end
  for _ in range(10):
      if not pg.get_by_role('button',name='These two add up').is_enabled(): break
      s=pg.locator('.board p code').first.inner_text();l,r=[int(x) for x in s.split('=')[0].split('+')];tot=int(s.split('=')[1])
      tgt=int(pg.locator('.board p').filter(has_text='target').first.inner_text().split('target')[1])
      if tot==tgt: bo('These two add up').click()
      elif tot<tgt: pg.get_by_role('button',name='Throw away left number (move L →)').click()
      else: pg.get_by_role('button',name='Throw away right number (← move R)').click()
  print(' after wrong move, tests:',T())
  bo('Start over').click()
  for _ in range(10):
      if not pg.get_by_role('button',name='These two add up').is_enabled(): break
      s=pg.locator('.board p code').first.inner_text();tot=int(s.split('=')[1]);tgt=int(pg.locator('.board p').filter(has_text='target').first.inner_text().split('target')[1])
      if tot==tgt: bo('These two add up').click()
      elif tot<tgt: pg.get_by_role('button',name='Throw away left number (move L →)').click()
      else: pg.get_by_role('button',name='Throw away right number (← move R)').click()
  print(' correct play, tests:',T())
  # 2.1 tasks
  pg.goto(U+'2.1');pg.wait_for_timeout(400);bo('Challenge').click();pg.wait_for_timeout(200)
  sk=pg.get_by_role('button',name='Skip and just play')
  if sk.count(): sk.first.click()
  print('2.1 boxes:',pg.locator('.board .cells .cell').count())
  last=pg.locator('.board ul.tests > li').last  # the tasks are choice buttons now
  last.get_by_role('button',name='5',exact=True).click();print(' answer before add:',co())
  bo('Add a student').click();print(' boxes after add:',pg.locator('.board .cells .cell').count())
  last.get_by_role('button',name='5',exact=True).click();print(' answer after add:',co())
  bo('Learn').click();bo('Challenge').click();pg.wait_for_timeout(200)
  sk=pg.get_by_role('button',name='Skip and just play')
  if sk.count(): sk.first.click()
  print(' boxes after leaving and returning:',pg.locator('.board .cells .cell').count())
  # 1.1 mystery guess first
  pg.goto(U+'1.1');pg.wait_for_timeout(400);bo('Challenge').click();pg.wait_for_timeout(200)
  sk=pg.get_by_role('button',name='Skip and just play')
  if sk.count(): sk.first.click()
  bo('log N').click();print('1.1 early guess:',co(),'|',T()[:40])
  bo('Make N ten times bigger').click();bo('N').click();print(' x10 wrong:',co())
  # 2.2 workloads counts hidden on wrong
  pg.goto(U+'2.2');pg.wait_for_timeout(400);bo('Challenge').click();pg.wait_for_timeout(200)
  job=pg.locator('.job').first;job.get_by_role('button',name='Unsorted array').click();print('2.2 wrong shows counts?',repr(job.locator('p.small').inner_text()[:40]))
  job.get_by_role('button',name='Sorted array',exact=True).click();print(' right shows:',job.locator('p.small').inner_text()[:60])
  # 1.4 ask, 1.3 halving
  pg.goto(U+'1.4');bo('Challenge').click();bo('Two loops, one pass').click();print('1.4 ask:',pg.locator('.board p.small.muted').first.inner_text())
  pg.goto(U+'1.3');pg.wait_for_timeout(300);bo('Halving').click();bo('n = 1,024').click();bo('n = 2,048').click();print('1.3 halving:',pg.locator('.board .coach').first.inner_text())
  print('errors',errs)
