# calc v0.11.58 · size v0.7.58 (22.12.2026): unsinnige Eingaben, Überlastung ohne NaN/Infinity, Dezimalzeichen, benannte Felder.
# Ohne Playwright: SKIP.
import os, sys, re, time, asyncio
HERE=os.path.dirname(os.path.abspath(__file__)); B='file://'+os.path.abspath(os.path.join(HERE,'..'))+'/'
try:
    from playwright.async_api import async_playwright
except ImportError:
    print('SKIP Playwright nicht installiert'); sys.exit(0)
fails=0
def check(name, ok, info=''):
    global fails; fails+=not ok; print('OK  ' if ok else 'FAIL', f'{name:72}', str(info)[:170])
SET="""([i,v])=>{ const e=document.getElementById(i), t=performance.now(); e.value=v; e.dispatchEvent(new Event('input',{bubbles:true}));
  const x=document.querySelector('.col-out').innerText; return {sum:(document.querySelector('.det-sum')||{}).innerText||'', bad:(x.match(/NaN|Infinity|undefined/)||[])[0]||'', txt:x, inv:e.getAttribute('aria-invalid'), ms:performance.now()-t}; }"""
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(); pg=await br.new_page(viewport={'width':1280,'height':900}); errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto(B+'size.html'); await pg.wait_for_timeout(500)
        L=dict(await pg.evaluate("KRAGR_KATALOG.size.de.flatMap(g=>g.i.map(i=>[g.n+'/'+i[0],i[1]]))"))
        async def offen(n, lang='de'):
            await pg.evaluate("l=>{localStorage.clear();localStorage.setItem('statiq-lang',l)}", lang); await pg.goto('about:blank'); await pg.goto(B+L[n]); await pg.wait_for_timeout(300)
        # früher hängender Tab
        for n,i,v,t in [('Stahl/Anschluss','an-n2','100000','Spalten'),('Holz/Verbindung','hv-n','100000','n in einer Reihe'),('Wasserbau/Druckstoß','wj-L','0.001','Leitungslänge')]:
            await offen(n); r=await pg.evaluate(SET,[i,v])
            check(f'{n}: {i} = {v} wird abgelehnt, ohne zu rechnen', t in r['sum'] and 'zwischen' in r['sum'] and r['inv']=='true' and r['ms']<1500, (r['sum'], round(r['ms'])))
        await offen('Stahlbeton/Balken'); r=await pg.evaluate(SET,['in-h','2'])
        check('Balkenhöhe 2 cm: Meldung mit Grenzen und Einheit', 'Höhe h muss zwischen 15 und 1000 cm liegen' in r['sum'], r['sum'])
        r=await pg.evaluate(SET,['in-h','60']); check('gültiger Wert: Markierung weg, Ergebnis wieder da', r['inv'] is None and 'erfüllt' in r['sum'], r['sum'])
        await pg.evaluate("document.querySelectorAll('.fold').forEach(c=>c.classList.add('closed'))"); r=await pg.evaluate(SET,['in-h','2'])
        check('auch bei zugeklappter Karte geprüft', 'Höhe h' in r['sum'], r['sum'])
        await offen('Stahlbeton/Balken','en'); r=await pg.evaluate(SET,['in-h','2']); check('Englisch: Meldung übersetzt', 'must be between 15 and 1000 cm' in r['sum'], r['sum'])
        # Überlastung: nicht erfüllt, verständlich, ohne NaN/Infinity
        for n,i,v,t in [('Stahlbeton/Stütze zweiachsig','sz-N','4000','Normalkraft ist größer'),('Stahlbeton/Platte zweiachsig','pz-q','300','Druckzone zu stark'),('Grundbau/Flachgründung','gf-HG','1500','keinen Grundbruchwiderstand'),('Mauerwerk/Schubwand','mh-V','300','Die Wand kippt'),('Holz/Abbrand','br-b','60','vollständig abgebrannt'),('Stahlbeton/Balken','in-h','15','')]:
            await offen(n); await pg.evaluate("document.querySelectorAll('.col-out .closed').forEach(c=>c.classList.remove('closed'))"); r=await pg.evaluate(SET,[i,v])
            alles=await pg.evaluate("LAST.res.C.map(c=>(c.steps||[]).join(' ')+' '+(c.note||'')).join(' ')")
            check(f'{n}: {i} = {v} überlastet, erklärt, kein NaN', not r['bad'] and not re.search('NaN|Infinity',alles) and 'nicht erfüllt' in r['sum'] and t in alles, (r['bad'], r['sum']))
        await offen('Holz/Satteldachträger'); r=await pg.evaluate(SET,['sd-hap','10000']); check('Satteldachträger über 45°: Hinweis', '45°' in r['sum'], r['sum'])
        # alle Nachweise: Felder benannt, Vorgaben nicht beanstandet, Extremwerte ohne NaN
        U=[]; V=[]; X=[]
        for n in L:
            await offen(n)
            u=await pg.evaluate("[...document.querySelectorAll('.col-in input:not([type=hidden]),.col-in select')].filter(e=>e.getClientRects().length && !(e.labels&&e.labels.length) && !e.getAttribute('aria-label') && !document.getElementById(e.getAttribute('aria-labelledby')) && !e.title).map(e=>e.id)")
            if u: U.append((n,u))
            if await pg.evaluate("document.querySelector('.col-in [aria-invalid=true]')!==null || !LAST"): V.append(n)
            x=await pg.evaluate("""()=>{ const out=[]; for(const e of [...document.querySelectorAll('.col-in input[type=number][id]')].filter(e=>e.getClientRects().length&&!e.disabled)){ const o=e.value;
                for(const v of ['0','','-5','0.001','100000']){ e.value=v; e.dispatchEvent(new Event('input',{bubbles:true})); const m=document.querySelector('.col-out').innerText.match(/NaN|Infinity|undefined/); if(m) out.push(e.id+'='+v+':'+m[0]); }
                e.value=o; e.dispatchEvent(new Event('input',{bubbles:true})); } return out; }""")
            if x: X.append((n,x[:4]))
        check('alle 59 Nachweise: jedes sichtbare Feld hat einen Namen', not U and len(L)==59, U)
        check('alle 59 Nachweise: Vorgabewerte liegen in den Grenzen', not V, V)
        check('alle 59 Nachweise: Extremwerte ohne NaN, Infinity, undefined', not X, X)
        # Schnittkräfte: Dezimalzeichen je Sprache
        for lang,rx,bad in [('de',r'\d,\d\d',r'\d\.\d'),('en',r'\d\.\d\d',r'\d,\d')]:
            await pg.evaluate("l=>{localStorage.clear();localStorage.setItem('statiq-lang',l)}", lang); await pg.goto(B+'calc.html'); await pg.wait_for_timeout(1000); f=[]
            for t in ['beam','cantilever','cont','frame']:
                await pg.evaluate("t=>showTab(t)",t); await pg.wait_for_timeout(400); s=await pg.evaluate("t=>document.getElementById('tab-'+t).innerText",t)
                if re.search(bad,s) or not re.search(rx,s): f.append((t,re.findall('.{8}'+bad+'.{4}',s)[:3]))
            check(f'Schnittkräfte {lang}: einheitliches Dezimalzeichen in allen vier Systemen', not f, f)
        await pg.evaluate("setCalcLang('de')"); await pg.evaluate("showTab('frame')"); await pg.wait_for_timeout(400)
        r=await pg.evaluate("[document.getElementById('f-res-Mmax').textContent, lastCalc.frame ? 1 : 0, document.querySelector('#frame-reactions-body td:nth-child(3)').textContent]")
        check('Sprachwechsel ohne Neuladen: Ergebnis mit Komma', ',' in r[0] and ',' in r[2], r)
        check('keine Skriptfehler', not errs, errs[:3]); await br.close()
asyncio.run(main())
print('FAILS:', fails)
