import {createRequire} from 'node:module'
import {spawn, execFileSync} from 'node:child_process'
import {resolve, dirname, join} from 'node:path'
import {pathToFileURL} from 'node:url'
import {mkdirSync, writeFileSync, renameSync, readFileSync, rmSync} from 'node:fs'
import {once} from 'node:events'
import assert from 'node:assert/strict'

const [source, destination, audio] = process.argv.slice(2)
assert(source && destination, 'node render.mjs scene.html NEW_FOLDER [music.wav]')
const scene=resolve(source), out=resolve(destination)
const {chromium}=createRequire(scene)('playwright')
const file=name=>join(out,name)
const run=(program,args)=>execFileSync(program,args,{maxBuffer:128*1024*1024})
const probe=path=>JSON.parse(run('ffprobe',['-v','error','-show_streams','-of','json',path])).streams
const ff=(...args)=>run('ffmpeg',['-nostdin','-v','error',...args])

// Positive energy changes in 10 ms windows, local threshold, 120 ms refractory period.
function onsets(path, duration) {
  const pcm=ff('-i',resolve(path),'-t',String(duration),'-vn','-ac','1','-ar','8000','-f','s16le','-')
  const levels=[], hits=[]
  for(let i=0;i+160<=pcm.length;i+=160){
    let sum=0
    for(let j=i;j<i+160;j+=2) sum+=pcm.readInt16LE(j)**2
    levels.push(Math.sqrt(sum/80))
  }
  const diff=levels.map((x,i)=>Math.max(0,x-(levels[i-1]??0)))
  for(let i=0;i<diff.length;i++){
    const local=diff.slice(Math.max(0,i-20),i+21)
    const mean=local.reduce((a,b)=>a+b,0)/local.length
    if(diff[i]>Math.max(100,mean*3) && diff[i]===Math.max(...diff.slice(Math.max(0,i-4),i+5))
        && i-(hits.at(-1)??-12)>=12) hits.push(i)
  }
  return hits.map(i=>i/100)
}

const browser=await chromium.launch()
try {
  const page=await browser.newPage()
  const errors=[]
  page.on('pageerror',e=>errors.push(e.message))
  page.on('requestfailed',r=>errors.push(r.url()))
  await page.goto(pathToFileURL(scene).href)
  const {width,height,fps,duration,sub=1,cuts=[]}=await page.evaluate(async()=>{
    await document.fonts.ready
    const {width,height,fps,duration,sub,cuts}=window.__motion
    return {width,height,fps,duration,sub,cuts}
  })
  const frames=Math.round(duration*fps)
  assert([width,height,fps,sub,frames].every(n=>Number.isSafeInteger(n)&&n>0))
  assert(width%2===0 && height%2===0 && sub<=16 && Math.abs(frames-duration*fps)<1e-6)
  assert(cuts.every(t=>Math.abs(t*fps-Math.round(t*fps))<1e-6),'Align cuts to frame boundaries')
  await page.setViewportSize({width,height})
  const hits=audio?onsets(audio,duration):[]
  const config={width,height,fps,duration,frames,sub,hits}
  mkdirSync(out)
  writeFileSync(file('timeline.json'),JSON.stringify(config,null,2))
  await page.evaluate(config=>{
    const canvas=document.querySelector('#c')
    if(canvas.width!==config.width || canvas.height!==config.height) throw Error('Canvas size mismatch')
    const ctx=canvas.getContext('2d')
    const draw=ctx.fillText.bind(ctx)
    window.issues=new Map()
    ctx.fillText=(value,x,y,max)=>{
      const text=String(value)
      const m=ctx.measureText(text)
      const matrix=ctx.getTransform()
      const corners=[x-m.actualBoundingBoxLeft,x+m.actualBoundingBoxRight].flatMap(u=>
        [y-m.actualBoundingBoxAscent,y+m.actualBoundingBoxDescent].map(v=>matrix.transformPoint({x:u,y:v})))
      const leak=/\b(undefined|NaN|null|lorem ipsum)\b|\[object Object\]/i.test(text)
      const clip=!max && corners.some(p=>p.x<0||p.x>canvas.width||p.y<0||p.y>canvas.height)
      if(ctx.globalAlpha>.2 && (clip||leak)){
        const key=(leak?'binding':'edge')+' '+text.slice(0,80)
        if(!issues.has(key)) issues.set(key,window.frameTime)
      }
      draw(value,x,y,max)
    }
    window.capture=async t=>{
      window.frameTime=t
      await window.__motion.seek(t,config.hits)
      return canvas.toDataURL('image/png').split(',')[1]
    }
  },config)
  const part=file('film.part.mp4')
  const inputs=audio?['-i',resolve(audio),'-map','0:v','-map','1:a:0','-af','apad','-c:a','aac','-b:a','192k']:[]
  const filters=sub===1?'null':"tmix=frames="+sub+",select='eq(mod(n,"+sub+"),"+(sub-1)+")',setpts=N/("+fps+"*TB)"
  const encoder=spawn('ffmpeg',['-v','error','-n','-f','image2pipe','-framerate',String(fps*sub),'-i','pipe:0',
    ...inputs,'-t',String(duration),'-vf',filters,'-r',String(fps),'-c:v','libx264','-crf','16','-pix_fmt','yuv420p',
    '-movflags','+faststart',part],{stdio:['pipe','ignore','inherit']})
  const done=once(encoder,'close')
  let failure
  encoder.stdin.on('error',e=>failure=e)
  try {
    for(let i=0;i<frames*sub;i++){
      const png=await page.evaluate(t=>window.capture(t),i/(fps*sub))
      if(errors.length || failure || encoder.stdin.destroyed) throw failure??Error(errors.join(', ')||'Encoder stopped')
      if(!encoder.stdin.write(Buffer.from(png,'base64'))) await once(encoder.stdin,'drain')
    }
    encoder.stdin.end()
    assert.equal((await done)[0],0,'Encoder failed')
    if(failure) throw failure
    const streams=probe(part)
    const v=streams.find(s=>s.codec_type==='video')
    assert.deepEqual([v.width,v.height,+v.nb_frames],[width,height,frames])
    assert(Math.abs(+v.duration-duration)<=1/fps)
    if(audio) assert(streams.some(s=>s.codec_type==='audio' && Math.abs(+s.duration-duration)<.05))
    ff('-xerror','-i',part,'-f','null','-')
    const alerts=await page.evaluate(()=>Array.from(window.issues))
    const log=execFileSync('ffmpeg',['-nostdin','-v','error','-i',part,'-vf',
      'blackdetect=d=0.1,freezedetect=d=0.7,metadata=print:file=-','-an','-f','null','-']).toString()
    const events=log.split(/\r?\n/).filter(l=>/^lavfi\.(black|freeze)/.test(l))
    const report={alerts,events,reviewRequired:true}
    writeFileSync(file('audit.json'),JSON.stringify(report,null,2))
    const n=Math.min(frames,24), cols=Math.min(4,n), rows=Math.ceil(n/cols)
    ff('-i',part,'-vf','fps='+n+'/'+duration+',scale=300:-2,tile='+cols+'x'+rows+':padding=3','-frames:v','1',file('sheet.png'))
    const template=readFileSync(new URL('./review.html',import.meta.url),'utf8')
    writeFileSync(file('review.html'),template.replace('/*CONFIG*/null',JSON.stringify(config)))
    renameSync(part,file('film.mp4'))
    console.log({frames,hits:hits.length,alerts,events})
    if(alerts.length||events.length) process.exitCode=2
  } finally {
    if(encoder.exitCode===null) encoder.kill()
    await done
    rmSync(part,{force:true})
  }
} finally {
  await browser.close()
}
