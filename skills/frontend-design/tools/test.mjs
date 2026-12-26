import assert from 'node:assert/strict'
import {spawnSync} from 'node:child_process'
import {createRequire} from 'node:module'
import {readFileSync,writeFileSync,mkdtempSync} from 'node:fs'
import {join} from 'node:path'
import {tmpdir} from 'node:os'
import {fileURLToPath} from 'node:url'
const {chromium}=createRequire(join(process.cwd(),'package.json'))('playwright')
const dir=mkdtempSync(join(tmpdir(),'frontend-qa-'))
const audit=fileURLToPath(new URL('./audit.mjs',import.meta.url))
const demo=new URL('../examples/components.html',import.meta.url)
function check(input,name,status,...args){
  const output=join(dir,name)
  const result=spawnSync(process.execPath,[audit,input,output,...args],{encoding:'utf8',timeout:60000})
  assert.equal(result.status,status,result.stderr+result.stdout)
  return JSON.parse(readFileSync(join(output,'audit.json'),'utf8')).report
}
const clean=check(fileURLToPath(demo),'reference',0)
assert.equal(clean.length,5)
const baseline=['--baseline',join(dir,'reference'),'--widths','390']
const same=check(fileURLToPath(demo),'same',0,...baseline)
assert.equal(same[0].comparison.changed,0)
check(fileURLToPath(demo),'dark',0,'--dark','--reduced')
const fixture=join(dir,'falhas visuais.html')
writeFileSync(fixture,'<!doctype html><h1 data-qa-align="a">Hi</h1><p data-qa-align="a" style="margin-left:6px;width:20px;overflow:hidden">Clipped</p><button style="position:absolute;top:200px;left:0">Test</button><div style="position:absolute;top:190px;left:0;width:500px;height:100px;background:black"></div><img width=20 height=20 src="missing.png"><script>throw Error("test")</script>')
const bad=check(fixture,'bad',2,...baseline)
const kinds=bad[0].findings.map(f=>f.kind)
for(const k of ['visual-change','alignment','text-clipping','covered-center','page-overflow','broken-image','javascript'])
  assert(kinds.includes(k),k+' absent: '+kinds)
const browser=await chromium.launch()
try{
  const page=await browser.newPage({viewport:{width:320,height:844}})
  page.setDefaultTimeout(3000)
  await page.goto(demo.href)
  await page.keyboard.press('Tab')
  await page.keyboard.press('ArrowRight')
  assert(await page.locator('#panel-touch').isVisible())
  assert(await page.locator('#panel-keys').isHidden())
  await page.keyboard.press('Home')
  assert(await page.locator('#panel-keys').isVisible())
  await page.click('summary')
  assert(await page.locator('details p').isVisible())
  await page.click('[data-ui-dialog]')
  assert(await page.locator('dialog').isVisible())
  await page.keyboard.press('Escape')
  assert(await page.locator('dialog').isHidden())
  assert(await page.locator('[data-ui-dialog]').evaluate(el=>el===document.activeElement))
  await page.click('[data-ui-dialog]')
  await page.click('dialog button')
  assert(await page.locator('dialog').isHidden())
}finally{await browser.close()}
console.log('Passed',dir)
