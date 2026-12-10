// Optional browser verification. Run after make build with Playwright and Chrome.
const {chromium} = require('playwright')
const assert = require('node:assert/strict')
const fs = require('node:fs')
const path = require('node:path')
const {pathToFileURL} = require('node:url')
async function main() {
  const dir = path.resolve('book/_book')
  const files = fs.readdirSync(dir).filter(f => f.endsWith('.html'))
  const browser = await chromium.launch({channel:'chrome'})
  try {
    for (const width of [1280,390]) {
      const page = await browser.newPage({viewport:{width,height:850}})
      const errors = []
      page.on('pageerror', e => errors.push(e.message))
      for (const file of files) {
        await page.goto(pathToFileURL(path.join(dir,file)).href)
        assert.ok(await page.locator('main h1').first().isVisible(),file)
        const excess = await page.evaluate(() => document.documentElement.scrollWidth - innerWidth)
        assert.ok(excess <= 1, file + ' overflow ' + excess + ' at ' + width)
        if (file === 'temas.html') {
          assert.equal(await page.locator('main details').count(),8)
          await page.locator('main summary').first().click()
          assert.equal(await page.locator('main details[open]').count(),1)
        }
        if (file === 'campo.html') {
          await page.locator('#perda').fill('35')
          assert.match(await page.locator('#resultado').innerText(), /empate/)
          await page.locator('#preparo').fill('10')
          assert.match(await page.locator('#resultado').innerText(), /B usa 35/)
        }
        if (file === 'contratos.html') {
          assert.equal(await page.locator('#ativos').innerText(),'Z, S, F')
          await page.locator('#virada').check()
          assert.equal(await page.locator('#encerrados').innerText(),'Z, A')
          await page.locator('#cancelar').check()
          assert.equal(await page.locator('#ativos').innerText(),'F')
          await page.locator('#virada').uncheck()
          assert.equal(await page.locator('#ativos').innerText(),'Z, F')
        }
        if (file === 'revisao.html') {
          const vote = async (values, pattern) => {
            for (const [i,key] of ['ra','rb','rc'].entries())
              await page.locator('#'+key).selectOption(values[i])
            await page.locator('#julgar').click()
            assert.match(await page.locator('#saldo').innerText(),pattern)
          }
          await vote(['','',''],/3 pendência/)
          await vote(['sim','nao','sim'],/2\/2.*1\/1/)
          await vote(['nao','sim','nao'],/0\/2.*0\/1/)
        }
        if (process.env.SHOTS && ['index.html','campo.html','contratos.html','revisao.html'].includes(file))
          await page.screenshot({path:path.join(process.env.SHOTS,width+'-'+file+'.png')})
      }
      assert.deepEqual(errors,[])
      console.log(files.length+' pages OK at '+width)
      await page.close()
    }
  } finally { await browser.close() }
}
main().catch(e=>{console.error(e); process.exitCode=1})
