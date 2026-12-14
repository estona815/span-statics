"""Exercise touch handoff and keyboard movement in offline Chrome."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import sys
with sync_playwright() as w:
 b=w.chromium.launch(channel='chrome')
 for width,height in [(320,568),(360,640),(568,320),(667,375),(844,390),(1280,720)]:
  p=b.new_page(offline=True,viewport=dict(width=width,height=height),has_touch=True)
  p.set_default_timeout(3500)
  errors=[]
  p.on('pageerror',lambda e:errors.append(str(e)))
  p.goto(Path(__file__).resolve().with_name('index.html').as_uri())
  def visible(selector):
   box=p.locator(selector).bounding_box()
   assert box and box['y']>=-1 and box['y']+box['height']<=height+1,(width,selector,box)
  for side in ['right','left']:
   if side=='left':p.tap('#switch')
   p.tap('button[value=B]')
   visible('#response')
   for case,right in [('A','7.50 N'),('B','15.00 N')]:
    p.tap('#take'+case)
    for sel in ['#position','#left','#right','section:first-of-type svg']:visible(sel)
    assert p.inner_text('#right')==right
    assert p.evaluate("document.activeElement.id==='position' && document.body.scrollWidth<=innerWidth")
    if '--screens' in sys.argv and case=='A' and side=='right' and width in (568,844):
     p.screenshot(path=f'viewport-{width}.png')
    p.keyboard.press('ArrowRight')
    assert p.inner_text('#right') in ('7.80 N','15.30 N')
  assert not errors
  print(width,height,'OK',flush=True)
  p.close()
 b.close()
