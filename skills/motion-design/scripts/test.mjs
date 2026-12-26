import {mkdtempSync,readFileSync,writeFileSync,copyFileSync} from 'node:fs'
import {resolve,join} from 'node:path'
import {pathToFileURL,fileURLToPath} from 'node:url'
import {spawnSync,execFileSync} from 'node:child_process'
import {createRequire} from 'node:module'
import assert from 'node:assert/strict'

const {chromium}=createRequire(resolve('package.json'))('playwright')
const dir=mkdtempSync(resolve('motion-test-'))
const path=name=>join(dir,name)
const src=name=>fileURLToPath(new URL(name,import.meta.url))
const json=name=>JSON.parse(readFileSync(path(name),'utf8'))
function render(status,...args){
  const result=spawnSync(process.execPath,[src('render.mjs'),...args.map(path)],{encoding:'utf8',timeout:90000})
  assert.equal(result.status,status,result.stderr)
}
for(const name of ['motion.js','example.html']) copyFileSync(src(name),path(name))
execFileSync('ffmpeg',['-v','error','-f','lavfi','-i',
  'aevalsrc=0.5*sin(2*PI*440*t)*lt(mod(t+0.25\\,0.5)\\,0.04):s=48000:d=3',path('clicks.wav')])
render(0,'example.html','valid','clicks.wav')
assert.deepEqual(json('valid/timeline.json').hits,[.25,.75,1.25,1.75,2.25,2.75])
assert.equal(json('valid/timeline.json').frames,90)
render(1,'example.html','valid')
writeFileSync(path('bad.html'),'<canvas id=c width=320 height=180></canvas><script>window.__motion={width:320,height:180,fps:30,duration:2,seek(t){let g=c.getContext("2d");g.fillStyle=t<1?"black":"white";g.fillRect(0,0,320,180);g.fillText("undefined",10,40);g.fillText("overflow",319,40)}}</script>')
render(2,'bad.html','bad')
const {alerts,events}=json('bad/audit.json')
assert.deepEqual(alerts.map(a=>a[0]),['binding undefined','edge overflow'])
assert(events.some(e=>e.includes('black_start')))
assert(events.some(e=>e.includes('freeze_start')))
const browser=await chromium.launch()
try{
  const page=await browser.newPage()
  page.setDefaultTimeout(5000)
  await page.goto(pathToFileURL(path('valid/review.html')).href)
  await page.waitForFunction(()=>document.querySelector('video').readyState>=2)
  await page.click('#next')
  await page.click('video')
  await page.fill('form input','Ajustar cor')
  await page.click('form button')
  const saved=page.waitForEvent('download')
  await page.click('#save')
  const notes=JSON.parse(readFileSync(await (await saved).path(),'utf8')).notes
  assert.equal(notes[0].frame,1)
  assert.equal(notes[0].text,'Ajustar cor')
  assert(Math.abs(notes[0].point.x-.5)<.005)
  await page.click('#back')
  await page.click('#play')
  await page.waitForFunction(()=>document.querySelector('video').currentTime>.2)
  await page.click('#play')
  await page.click('li button')
  assert.equal(await page.inputValue('input[type=range]'),'1')
}finally{await browser.close()}
console.log('Passed:',dir)
