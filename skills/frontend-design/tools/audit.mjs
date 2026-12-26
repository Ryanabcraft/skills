import {createRequire} from 'node:module'
import {resolve,join} from 'node:path'
import {pathToFileURL} from 'node:url'
import {readFileSync,writeFileSync,mkdirSync} from 'node:fs'
import {parseArgs} from 'node:util'

const {values,positionals:[target,output]}=parseArgs({allowPositionals:true,options:{
  baseline:{type:'string'}, widths:{type:'string',default:'320,360,390,768,1440'},
  dark:{type:'boolean'}, ready:{type:'string'}, reduced:{type:'boolean'}
}})
if(!target||!output) throw Error('node audit.mjs URL_OR_HTML NEW_DIR [--baseline DIR] [--dark] [--reduced] [--ready selector]')
const widths=[...new Set(values.widths.split(',').map(Number))]
if(!widths.every(w=>Number.isInteger(w)&&w>=240&&w<=3840)) throw Error('Invalid widths')
const url=/^https?:\/\//i.test(target)?new URL(target):pathToFileURL(resolve(target))
const {chromium}=createRequire(resolve('package.json'))('playwright')
mkdirSync(output)
const report=[]
const browser=await chromium.launch()
try {
  for(const width of widths){
    const height=width<600?844:960
    const page=await browser.newPage({viewport:{width,height},deviceScaleFactor:1,
      colorScheme:values.dark?'dark':'light',reducedMotion:values.reduced?'reduce':'no-preference'})
    const findings=[]
    const entry={width,height,findings}
    report.push(entry)
    page.on('pageerror',e=>findings.push({kind:'javascript',message:e.message.slice(0,300)}))
    const response=await page.goto(url.href,{waitUntil:'load',timeout:30000})
    if(response && !response.ok()) throw Error('HTTP '+response.status())
    if(values.ready) await page.locator(values.ready).first().waitFor({timeout:10000})
    await page.evaluate(async()=>{
      await document.fonts.ready
      await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(()=>r())))
    })
    const screenshot=join(output,width+'.png')
    await page.screenshot({path:screenshot,fullPage:true,animations:'disabled',caret:'hide'})
    findings.push(...await page.evaluate(inspect))
    await page.close()
    if(values.baseline){
      const ref=join(values.baseline,width+'.png')
      const blank=await browser.newPage()
      const {png,...stats}=await blank.evaluate(compare,[ref,screenshot].map(p=>readFileSync(p).toString('base64')))
      await blank.close()
      writeFileSync(join(output,width+'-diff.png'),Buffer.from(png,'base64'))
      entry.comparison=stats
      if(stats.changed) findings.push({kind:'visual-change',...stats})
    }
    console.log(width,findings.length,'signals')
  }
  if(report.some(r=>r.findings.length)) process.exitCode=2
} finally {
  await browser.close()
  writeFileSync(join(output,'audit.json'),JSON.stringify({options:values,report},null,2))
}

function inspect(){
  const findings=[],groups=new Map()
  const id=e=>e.id?'#'+e.id:e.localName+':nth-child('+(Array.from(e.parentElement?.children??[]).indexOf(e)+1)+')'
  const label=e=>[e.parentElement,e].filter(Boolean).map(id).join(' > ')
  const add=(kind,e,extra={})=>findings.push({kind,element:label(e),...extra})
  const root=document.documentElement
  if(root.scrollWidth>root.clientWidth+1) add('page-overflow',root,{pixels:root.scrollWidth-root.clientWidth})
  for(const el of document.querySelectorAll('body *')){
    const r=el.getBoundingClientRect()
    if(!r.width||!r.height||getComputedStyle(el).visibility!=='visible') continue
    if(el.matches('img')&&el.complete&&!el.naturalWidth) add('broken-image',el)
    if(el.matches('h1,h2,h3,p,button,label,[data-qa-text]')){
      const s=getComputedStyle(el)
      if((/hidden|clip/.test(s.overflowX)&&el.scrollWidth>el.clientWidth+1)||
         (/hidden|clip/.test(s.overflowY)&&el.scrollHeight>el.clientHeight+1)) add('text-clipping',el)
    }
    if(el.dataset?.qaAlign){
      const key=el.dataset.qaAlign, edge=el.dataset.qaEdge||'left'
      if(!['left','right','top','bottom'].includes(edge)) throw Error('Unknown edge '+edge)
      const group=key+' '+edge
      if(!groups.has(group)) groups.set(group,{value:r[edge],name:label(el)})
      const first=groups.get(group),delta=r[edge]-first.value
      if(Math.abs(delta)>1) add('alignment',el,{group,delta,against:first.name})
    }
    if(!el.matches('button,a[href],input,select,textarea,[role=button],[data-qa-hit]') ||
       el.matches(':disabled,[aria-disabled=true]')||el.closest('[inert]'))continue
    const x=r.left+r.width/2,y=r.top+r.height/2
    if(x<0||y<0||x>=innerWidth||y>=innerHeight)continue
    const stack=document.elementsFromPoint(x,y)
    if(stack.includes(el)&&!el.contains(stack[0]))add('covered-center',el,{by:label(stack[0])})
  }
  return findings
}

async function compare(images){
  const [a,b]=await Promise.all(images.map(async data=>{
    const img=new Image()
    img.src='data:image/png;base64,'+data
    await img.decode()
    return img
  }))
  const w=Math.max(a.width,b.width),h=Math.max(a.height,b.height)
  if(w*h>32000000) throw Error('Compare smaller sections (32 MP limit)')
  const canvas=document.createElement('canvas')
  canvas.width=w
  canvas.height=h
  const ctx=canvas.getContext('2d',{willReadFrequently:true})
  function pixels(img){
    ctx.clearRect(0,0,w,h)
    ctx.drawImage(img,0,0)
    return ctx.getImageData(0,0,w,h)
  }
  const left=pixels(a).data,result=pixels(b),right=result.data
  let changed=0
  for(let i=0;i<right.length;i+=4){
    const x=i/4%w,y=Math.floor(i/4/w)
    const missing=(x>=a.width||y>=a.height)!==(x>=b.width||y>=b.height)
    const diff=missing||Math.max(Math.abs(left[i]-right[i]),Math.abs(left[i+1]-right[i+1]),
      Math.abs(left[i+2]-right[i+2]),Math.abs(left[i+3]-right[i+3]))>16
    if(diff) changed++
    const gray=right[i+1]*.45+40
    right[i]=diff?255:gray
    right[i+1]=diff?35:gray
    right[i+2]=diff?105:gray
    right[i+3]=255
  }
  ctx.putImageData(result,0,0)
  return {changed,percent:100*changed/(w*h),reference:[a.width,a.height],actual:[b.width,b.height],
    png:canvas.toDataURL().split(',')[1]}
}
