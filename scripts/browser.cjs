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
        if (file === 'economia.html') {
          const saldo=async re=>assert.match(await page.innerText('#saldo-e'),re)
          await saldo(/Economia de 6 min.*demanda 14/)
          await page.fill('#volume-e','13')
          await saldo(/Acréscimo de 3/)
          await page.fill('#revisao-e','14')
          await page.fill('#fixo-e','0')
          await saldo(/Empate.*Nenhum volume/)
        }
        if (file === 'adocao.html') {
          const saldo=async re=>assert.match(await page.innerText('#saldo-j'),re)
          await saldo(/aceites 30.*recusas 0/)
          await page.selectOption('#regra-j','literal')
          await saldo(/aceites 30.*recusas 30.*aceitas 60/)
          await page.fill('#ruins-j','100')
          await saldo(/aceites 75.*recusas 0/)
          await page.selectOption('#regra-j','externo')
          await saldo(/aceites 0.*recusas 0.*aceitas 0/)
        }
        if (file === 'valor.html') {
          const saldo=async re=>assert.match(await page.innerText('#saldo-s'),re)
          await saldo(/45 min.*empate/)
          await page.fill('#min-s','0')
          await saldo(/41,25 min.*ganho/)
          await page.check('#reabre-s')
          await saldo(/2\/4.*perda/)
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
        if (file === 'fronteiras.html') {
          const valor=async n=>assert.match(await page.locator('#saldo-pedidos').innerText(),new RegExp('Saldo '+n+'\\.'))
          await valor(1387)
          await page.check('#produtor')
          await valor(1387)
          await page.check('#leitor')
          await valor(397)
          await page.uncheck('#produtor')
          await valor(1387)
          await page.check('#produtor')
        }
        if (file === 'migracao.html') {
          const texto=async id=>page.locator('#'+id).innerText()
          assert.match(await texto('comparacao-h'),/no prazo.*vencido/)
          await page.selectOption('#hora-h','depois')
          assert.match(await texto('comparacao-h'),/vencido.*vencido/)
          assert.match(await texto('retorno-h'),/Preservar/)
          await page.uncheck('#gravado')
          assert.match(await texto('retorno-h'),/possível/)
          await page.check('#gravado')
          await page.selectOption('#hora-h','limite')
        }
        if (file === 'autoridade.html') {
          const conferir=async re=>assert.match(await page.locator('#decisao-l08').innerText(),re)
          await conferir(/permitida/)
          await page.check('#alegacao')
          await page.selectOption('#acao-l08','publicar')
          await conferir(/fora do escopo/)
          await page.selectOption('#acao-l08','previa')
          await page.check('#troca')
          await conferir(/conteúdo diferente/)
          await page.uncheck('#troca')
          await page.check('#revogada')
          await conferir(/revogada/)
          await page.uncheck('#revogada')
          await page.fill('#tempo-l08','110')
          await conferir(/prazo encerrado/)
        }
        if (file === 'integracao.html') {
          const prazo=async n=>assert.ok((await page.innerText('#tempos')).includes('Paralelo '+n+' min'))
          await prazo(22)
          await page.fill('#fila-b','8')
          await prazo(30)
          await page.check('#refazer-b')
          await prazo(35)
          await page.fill('#preparo-b','10')
          await prazo(41)
        }
        if (file === 'retomada.html') {
          const acao=async re=>assert.match(await page.innerText('#proxima'),re)
          await acao(/Confirmar/)
          await page.selectOption('#recibo','ausente')
          await acao(/Enviar/)
          await page.check('#revogacao')
          await acao(/Reter/)
          await page.check('#deriva')
          await acao(/Revisar/)
          await page.selectOption('#recibo','incerto')
          await acao(/Conciliar/)
        }
        if (file === 'operacao.html') {
          const escolha=async re=>assert.match(await page.innerText('#acao-canario'),re)
          await escolha(/Aguardar/)
          await page.fill('#pares','4')
          await escolha(/Aguardar/)
          await page.check('#estorno')
          await escolha(/Avançar/)
          await page.check('#cego')
          await escolha(/Interromper/)
          await page.uncheck('#cego')
          await page.fill('#pares','1')
          await page.check('#diverge')
          await escolha(/Interromper/)
        }
        if (file === 'habilidades.html') {
          const verificar = async (escolhas, esperado) => {
            for (const [i, id] of ['original','reembalado','trocado'].entries())
              await page.locator('#pacotes #'+id).selectOption(escolhas[i])
            await page.locator('#conferir-pacotes').click()
            assert.match(await page.locator('#resposta-pacotes').innerText(), esperado)
          }
          await verificar(['','',''], /Faltam decisões/)
          await verificar(['reter','seguir','vinculo'], /original.*comentário.*sala antiga/)
          await verificar(['seguir','vinculo','reter'], /Três decisões corretas/)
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
        if (process.env.SHOTS && ['index.html','campo.html','contratos.html','revisao.html','fronteiras.html','migracao.html','autoridade.html','integracao.html','retomada.html','operacao.html','economia.html','adocao.html','valor.html'].includes(file))
          await page.screenshot({path:path.join(process.env.SHOTS,width+'-'+file+'.png')})
      }
      assert.deepEqual(errors,[])
      console.log(files.length+' pages OK at '+width)
      await page.close()
    }
  } finally { await browser.close() }
}
main().catch(e=>{console.error(e); process.exitCode=1})
