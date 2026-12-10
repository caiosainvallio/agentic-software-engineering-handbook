// Real keyboard and download against the local reference server. No external service.
const {chromium} = require('playwright')
const {spawn} = require('node:child_process')
const {once} = require('node:events')
const {createInterface} = require('node:readline')
const fs = require('node:fs')
const assert = require('node:assert/strict')

async function journey(browser, width, now, initial, expired) {
  const server = spawn('python3',['-B','-m','agenda','--porta','0','--agora',now],
                       {stdio:['ignore','pipe','inherit']})
  const lines = createInterface({input:server.stdout})
  const context = await browser.newContext({viewport:{width,height:850},acceptDownloads:true})
  try {
    const url = await new Promise((resolve,reject)=>{
      lines.once('line',resolve)
      server.once('exit',()=>reject(new Error('Servidor encerrado antes de iniciar')))
      server.once('error',reject)
    })
    const page = await context.newPage()
    await page.goto(url)
    const ids = () => page.locator('tbody tr td:first-child').allTextContents()
    assert.deepEqual(await ids(),Array.from(initial))
    await page.keyboard.press('Tab')
    assert.equal(await page.getByRole('radio',{name:'Acompanhar'}).evaluate(e=>e===document.activeElement),true)
    await page.keyboard.press('ArrowDown')
    await page.keyboard.press('Tab')
    assert.equal(await page.getByRole('button',{name:'Aplicar'}).evaluate(e=>e===document.activeElement),true)
    await Promise.all([page.waitForURL('**/?visao=vencidos'),page.keyboard.press('Enter')])
    assert.deepEqual(await ids(),Array.from(expired))
    if(!expired) assert.ok(await page.getByText('Nenhum edital nesta visão.').isVisible())
    assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1))
    for(let i=0;i<3;i++) await page.keyboard.press('Tab')
    const link = page.getByRole('link',{name:/Exportar/})
    assert.ok(await link.evaluate(e=>e===document.activeElement))
    const [download] = await Promise.all([page.waitForEvent('download'),page.keyboard.press('Enter')])
    const rows = fs.readFileSync(await download.path(),'utf8').trim().split(/\r?\n/)
    assert.equal(rows.shift(),'Edital,Prazo,Situação')
    assert.deepEqual(rows.map(r=>r.split(',')[0]),Array.from(expired))
    if(process.env.SHOTS) await page.screenshot({path:process.env.SHOTS+'/'+width+'-agenda-'+(expired||'vazia')+'.png'})
    await page.keyboard.press('Shift+Tab')
    await page.keyboard.press('Shift+Tab')
    await page.keyboard.press('ArrowDown')
    await page.keyboard.press('Tab')
    await Promise.all([page.waitForURL('**/?visao=todos'),page.keyboard.press('Enter')])
    assert.deepEqual(await ids(),Array.from('ZASCF'))
    console.log('OK',width,now)
  } finally {
    server.kill()
    if(server.exitCode===null && server.signalCode===null) await once(server,'exit')
    await context.close()
  }
}
async function main(){
  const browser=await chromium.launch({channel:'chrome'})
  try {
    for(const width of [1280,390]){
      await journey(browser,width,'2026-05-13T02:59:59+00:00','ZSF','A')
      await journey(browser,width,'2026-05-13T03:00:00+00:00','SF','ZA')
      await journey(browser,width,'2026-05-10T15:00:00+00:00','ZASF','')
    }
  } finally {await browser.close()}
}
main().catch(e=>{console.error(e);process.exitCode=1})
