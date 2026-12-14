"""Run with Python 3, Playwright and Chrome installed."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import sys,itertools
url=Path(__file__).with_name('index.html').resolve().as_uri()
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='chrome')
 for width in [320,390,1280]:
  p=b.new_page(offline=True,viewport=dict(width=width,height=940))
  p.set_default_timeout(2500)
  errors=[]
  p.on('pageerror',lambda e:errors.append(str(e)))
  p.on('request',lambda r:errors.append(r.url) if r.url!=url else None)
  p.goto(url)
  assert p.inner_text('#left')=='45.00 N' and p.inner_text('#right')=='15.00 N'
  p.locator('#position').press('End')
  assert p.inner_text('#right')=='60.00 N'
  if width==1280:
   print('Grid:',p.evaluate("""()=>{
    const get=id=>document.getElementById(id)
    let n=0
    for(let L=2;L<=12;L++)for(let P=0;P<=100;P+=5)for(let k=0;k<=200;k++){
      get('span').value=L; get('load').value=P; get('position').value=k/2
      get('position').dispatchEvent(new Event('input'))
      const exact=u=>Math.floor(u/1000)+'.'+String(u%1000).padStart(3,'0').replace(/0$/,'')
      if(get('left').textContent!==exact(P*(200-k)*5)+' N'||
         get('right').textContent!==exact(P*k*5)+' N'||
         !get('positionValue').value.startsWith(exact(L*k*5)+' m ')||
         !get('balance').textContent.includes(exact(P*L*k*5)+' N·m')||
         (get('force').style.visibility==='hidden')!==(P===0))throw Error([L,P,k].join())
      n++
    }
    return n
   }"""))
   p.reload()
  p.locator('#start').focus()
  assert p.inner_text('#response')==''
  p.locator('.choices button[value="B"]').press('Enter')
  assert 'Right 7.50 N' in p.inner_text('#compare') and 'Right 15.00 N' in p.inner_text('#compare')
  assert p.evaluate('document.body.scrollWidth<=innerWidth')
  if '--capture' in sys.argv and width!=320:
   with open('screen-'+str(width)+'.png','xb') as f:f.write(p.locator('#lesson').screenshot())
  if width==390:
   p.reload()
   p.locator('#position').fill('50')
   assert p.inner_text('#left')==p.inner_text('#right')=='30.00 N'
   print('Prediction cases:',p.evaluate("""()=>{
    const get=id=>document.getElementById(id)
    let n=0
    for(let k=0;k<=4;k++)for(let P of [0,30,60]){
     get('start').value=k;get('weight').value=P
     get('weight').dispatchEvent(new Event('change'))
     if(get('response').textContent||get('compare').innerText.includes('Right '))throw Error('stale')
     for(const side of ['right','left']){
     if(!get('question').innerText.includes(side))throw Error('target')
     for(const btn of document.querySelectorAll('.choices button')){
      btn.click()
      const moments=[6*k,12*k].map(x=>P*(side==='right'?x:48-x))
      const expected=moments[0]===moments[1]?'tie':moments[0]>moments[1]?'A':'B'
      if(get('response').textContent.startsWith('Correct.')!==(btn.value===expected))throw Error('verdict')
      for(const [i,panel] of Array.from(document.querySelectorAll('.case')).entries()){
        const right=P*k*(i+1)/8
        if(!panel.innerText.includes('Right '+right.toFixed(2)+' N')||!panel.innerText.includes('Left '+(P-right).toFixed(2)+' N'))throw Error('forces')
      }
      n++
     }
     get('switch').click()
     if(get('response').textContent||get('compare').innerText.includes('Right ')||document.querySelector('.choices [aria-pressed=true]'))throw Error('target leak')
     }
    }
    return n
   }"""))
  p.click('#reset')
  p.locator('#switch').press('Enter')
  assert 'left reaction' in p.inner_text('#question')
  p.locator('button[value=A]').press('Space')
  assert p.inner_text('#response').startswith('Correct.') and '52.50 N' in p.inner_text('#response')
  assert p.evaluate('document.body.scrollWidth<=innerWidth')
  p.click('#reset')
  assert 'right reaction' in p.inner_text('#question')
  assert p.inner_text('#response')=='' and p.input_value('#start')=='1'
  assert p.is_hidden('#transfer')
  for k in range(5):
   for force in [0,30,60]:
    p.select_option('#start',str(k))
    p.select_option('#weight',str(force))
    p.click('button[value=B]')
    for i,label in enumerate('AB'):
     panel=p.locator('.case').nth(i).inner_text()
     p.click('#take'+label)
     assert p.input_value('#span')=='12' and float(p.input_value('#position'))==k*12.5*(i+1)
     assert p.input_value('#load')==str(force)
     assert 'Left '+p.inner_text('#left') in panel and 'Right '+p.inner_text('#right') in panel
     assert p.evaluate("document.activeElement.id==='position' && document.body.scrollWidth<=innerWidth")
   p.click('#switch')
   assert p.is_hidden('#transfer')
  assert not errors,errors
  print(width,'offline, keyboard, reset OK')
  p.close()
 b.close()
