import {chromium} from 'playwright';
import assert from 'node:assert/strict';
import {spawn} from 'node:child_process';
import {once} from 'node:events';
import {createServer} from 'node:net';

const probe=createServer();probe.listen(0,'127.0.0.1');await once(probe,'listening');
const port=probe.address().port;await new Promise(resolve=>probe.close(resolve));
const server=spawn('python3',['-m','http.server',String(port),'--bind','127.0.0.1','--directory','build'],{stdio:'ignore'});
const base=`http://127.0.0.1:${port}/`;
let browser;
try {
  for(let i=0;i<50;i++) {try {if((await fetch(base)).ok)break;}catch{} await new Promise(r=>setTimeout(r,100));}
  browser=await chromium.launch({headless:true,...(process.env.CHROMIUM_PATH?{executablePath:process.env.CHROMIUM_PATH}:{})});
  const context=await browser.newContext({viewport:{width:1440,height:1000},reducedMotion:'reduce'});
  const page=await context.newPage(),errors=[],requests=[];
  page.on('pageerror',e=>errors.push(String(e)));page.on('request',r=>requests.push(r.url()));
  await page.goto(base);assert.equal(await page.title(),'Matthew Aldous · Engineering, architecture & independent projects');
  assert.equal(await page.locator('[data-category]').count(),10);
  assert.equal(await page.locator('[data-category]').filter({hasText:/lixit/i}).count(),0);
  assert.equal(await page.getByRole('heading',{name:'Projects',exact:true}).count(),1);
  await page.locator('[data-filter="research"]').click();assert.equal(await page.locator('[data-category]:visible').count(),6);
  await page.locator('[data-filter="all"]').click();assert.equal(await page.locator('[data-category]:visible').count(),10);
  for(const width of [320,390,768,1440]){await page.setViewportSize({width,height:1000});assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));}
  await page.goto(base+'recruiters.html');await page.waitForFunction(()=>!document.querySelector('#recruiter-submit').disabled);
  assert.equal(await page.locator('.recruiter-skill').count(),94);
  for(const width of [320,390,768,1440]){await page.setViewportSize({width,height:1000});assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));}
  await page.waitForLoadState('networkidle');requests.length=0;
  await page.locator('#requirements').fill('Kubernetes and TypeScript\nzzznomatchzzz\n<img src=x onerror=alert(1)>');
  await page.locator('#recruiter-submit').click();assert.equal(await page.locator('.recruiter-result').count(),3);
  assert.equal(await page.locator('#recruiter-results img').count(),0);assert((await page.locator('#recruiter-results').innerText()).includes('Kubernetes'));
  assert((await page.locator('#recruiter-results').innerText()).includes('No recognized terms'));
  await page.waitForTimeout(100);assert.deepEqual(requests,[], 'Search must not transmit pasted requirements');
  await page.locator('#recruiter-clear').click();assert.equal(await page.locator('#requirements').inputValue(),'');
  await page.locator('#requirements').fill(Array(121).fill('Python').join('\n'));await page.locator('#recruiter-submit').click();
  assert.equal(await page.locator('.recruiter-result').count(),50);await page.getByRole('button',{name:'Show next 50 requirements'}).click();
  assert.equal(await page.locator('.recruiter-result').count(),100);await page.getByRole('button',{name:'Show next 21 requirements'}).click();
  assert.equal(await page.locator('.recruiter-result').count(),121);
  // Fresh origins follow the OS, including changes, until a user persists a choice.
  for(const initial of ['light','dark']){
    const themeContext=await browser.newContext({colorScheme:initial,viewport:{width:390,height:844},reducedMotion:'reduce'});
    try{
      const themePage=await themeContext.newPage();
      const ready=()=>themePage.waitForFunction(()=>document.querySelector('#portfolio-theme').title==='Switch to '+(document.documentElement.dataset.theme==='dark'?'light':'dark')+' theme');
      await themePage.goto(base);await ready();
      assert.equal(await themePage.locator('html').getAttribute('data-theme'),initial);
      assert.equal(await themePage.locator('#portfolio-theme').getAttribute('role'),'switch');
      assert.equal(await themePage.evaluate(()=>localStorage.getItem('offmenu-color-theme')),null);
      const changed=initial==='light'?'dark':'light';
      await themePage.emulateMedia({colorScheme:changed});
      await themePage.waitForFunction(expected=>document.documentElement.dataset.theme===expected,changed);
      await themePage.locator('#portfolio-theme').click();
      const selected=initial;
      assert.equal(await themePage.locator('html').getAttribute('data-theme'),selected);
      assert.equal(await themePage.locator('#portfolio-theme').getAttribute('aria-checked'),String(selected==='dark'));
      assert.equal(await themePage.evaluate(()=>localStorage.getItem('offmenu-color-theme')),selected);
      await themePage.reload();
      assert.equal(await themePage.locator('html').getAttribute('data-theme'),selected);
      await themePage.goto(base+'recruiters.html');await ready();
      assert.equal(await themePage.locator('html').getAttribute('data-theme'),selected);
      await themePage.locator('#portfolio-theme').click();
      assert.equal(await themePage.locator('html').getAttribute('data-theme'),changed);
      await themePage.reload();
      assert.equal(await themePage.locator('html').getAttribute('data-theme'),changed);
      await themePage.goto(base);
      assert.equal(await themePage.locator('html').getAttribute('data-theme'),changed);
    }finally{await themeContext.close();}
  }
  // Distinguish browser locale negotiation from actual application translation.
  const localeMatrix=[];
  for (const [locale,assessment] of [['en-AU','English baseline; regional formatting untested'],['en-GB','English baseline; regional formatting untested'],['es-MX','Translation not packaged'],['ar-JO','Translation and RTL not packaged'],['ja-JP','Translation not packaged']]) {
    const localeContext=await browser.newContext({locale,viewport:{width:390,height:844},reducedMotion:'reduce'});
    try {
      const visitor=await localeContext.newPage();
      for (const path of ['', 'recruiters.html', 'architecture.html']) {
        await visitor.goto(base+path);
        assert.equal(await visitor.locator('html').getAttribute('lang'),'en');
        assert.equal(await visitor.evaluate(()=>getComputedStyle(document.documentElement).direction),'ltr');
      }
      localeMatrix.push({locale,documentLanguage:'en',documentDirection:'ltr',assessment});
    } finally { await localeContext.close(); }
  }
  const recovery=await browser.newContext({locale:'en-AU',viewport:{width:390,height:844},reducedMotion:'reduce'});
  let interruptCorpus=true;
  try {
    await recovery.route('**/recruiter-evidence.json',route=>interruptCorpus?route.abort():route.continue());
    const visitor=await recovery.newPage();
    await visitor.goto(base);
    await visitor.keyboard.press('Tab');
    assert.equal(await visitor.evaluate(()=>document.activeElement.textContent.trim()),'Skip to content');
    await visitor.keyboard.press('Enter');
    assert.equal(await visitor.evaluate(()=>location.hash),'#main');
    await visitor.goto(base+'recruiters.html');
    await visitor.locator('#recruiter-status').filter({hasText:/Search could not load.*reload to try again/}).waitFor();
    assert(await visitor.locator('#recruiter-submit').isDisabled());
    assert(await visitor.getByRole('heading',{name:'Skills, technology and evidence'}).isVisible());
    interruptCorpus=false;
    await visitor.reload();
    await visitor.waitForFunction(()=>!document.querySelector('#recruiter-submit').disabled);
    await visitor.locator('#requirements').focus();
    await visitor.keyboard.type('Kubernetes');
    for(let steps=0;steps<6 && await visitor.evaluate(()=>document.activeElement.id)!=='recruiter-submit';steps++) {
      await visitor.keyboard.press('Tab');
    }
    assert.equal(await visitor.evaluate(()=>document.activeElement.id),'recruiter-submit');
    await visitor.keyboard.press('Enter');
    assert.match(await visitor.locator('#recruiter-results').innerText(),/Kubernetes/);
  } finally { await recovery.close(); }
  console.log(JSON.stringify({localeMatrix,keyboardAndRecovery:'PASS',localizationAcceptance:'BLOCKED: translated locales and Arabic RTL not packaged'}));
  await page.goto(base+'architecture.html');await page.waitForSelector('#scene');
  assert.deepEqual(errors,[]);
  console.log(JSON.stringify({result:'PASS',browser:browser.version(),pages:3,widths:[320,390,768,1440],projectCards:10,evidenceSkills:94,paginationRows:121,searchNetworkRequests:0,checks:['project filters','responsive layout','search','unknown input','XSS-safe text','clear','pagination','initial system light/dark','system theme changes','persistent accessible theme switches on both pages','architecture load']}));
} finally {if(browser)await browser.close();server.kill();}
