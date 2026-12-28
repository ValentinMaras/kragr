# Wissen › Mathematik › Analysis › „Analysis am Balken“ (ref v0.3.88): Stelle des größten Moments schätzen, auflösen, Last verschieben; Übung.
# Einfeldträger L = 6 m, q = 4 kN/m, F = 12 kN bei a. Sollwerte von Hand:
#   a = 1,5: A = (4·6·3 + 12·4,5)/6 = 21, B = 36 − 21 = 15; rechts von F: Q = 9 − 4x = 0 → x = 2,25; max M = 21·2,25 − 2·2,25² − 12·0,75 = 28,125
#   a = 0,5: A = 12 + 11 = 23; (23 − 12)/4 = 2,75; max M = 23·2,75 − 2·2,75² − 12·2,25 = 21,125
#   a = 3,0: A = 18; Q springt bei x = 3 von +6 auf −6; max M = 18·3 − 2·9 = 36
#   a = 5,5: A = 12 + 1 = 13; Q = 0 bei x = 13/4 = 3,25 links von F; max M = 13·3,25 − 2·3,25² = 21,125
#   a = 6,0: Last über dem Lager: A = 12, B = 24; x = 3; max M = q·L²/8 = 18
import os, sys, asyncio
HERE=os.path.dirname(os.path.abspath(__file__)); BASE=os.path.abspath(os.path.join(HERE,'..')); B='file://'+BASE+'/'
try:
    from playwright.async_api import async_playwright
except ImportError:
    print('SKIP Playwright nicht installiert'); sys.exit(0)
fails=0
def check(name, ok, info=''):
    global fails; fails+=not ok; print('OK  ' if ok else 'FAIL', f'{name:72}', str(info)[:230])
U=B+'ref.html#/mathematik/analysis/balken'
OUT="document.getElementById('ab-out').innerText.replace(/\\s+/g,' ')"; FIG="document.getElementById('ab-fig').textContent"
SET="([i,v])=>{const e=document.getElementById(i); e.value=v; e.dispatchEvent(new Event('input',{bubbles:true}))}"
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(); errs=[]
        pg=await br.new_page(viewport={'width':390,'height':844}); pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto(B+'ref.html'); await pg.evaluate("localStorage.setItem('statiq-lang','de')"); await pg.goto('about:blank'); await pg.goto(U); await pg.wait_for_timeout(900)
        for a,A,Bk,x,M in [(1.5,21,15,2.25,28.125),(0.5,23,13,2.75,21.125),(3,18,18,3,36),(5.5,13,23,3.25,21.125),(6,12,24,3,18)]:
            r=await pg.evaluate("a=>{const r=abRechnung(a); return [r.A,r.B,r.x0,r.Mmax]}",a)
            check(f'a = {a}: A, B, Stelle und max M wie von Hand', all(abs(u-v)<1e-9 for u,v in zip(r,[A,Bk,x,M])), r)
        f=await pg.evaluate(FIG); check('Vor dem Auflösen sind Ergebnis und Regler der Last verborgen', 'max M' not in f and not await pg.is_visible('#ab-a') and await pg.is_visible('#ab-g'), f)
        await pg.evaluate(SET,['ab-g','1.5']); await pg.click('#ab-los'); t=await pg.evaluate(OUT); f=await pg.evaluate(FIG)
        check('Schätzung 1,50 m: Abweichung 0,75 m, x = 2,25 m', 'Abweichung deiner Schätzung: 0,75 m' in t and 'x = 2,25 m' in t, t)
        check('Bild: +21,0 kN, −15,0 kN, max M = 28,13 kNm', '+21,0 kN' in f and '−15,0 kN' in f and 'max M = 28,13 kNm' in f, f)
        await pg.evaluate(SET,['ab-a','3']); t=await pg.evaluate(OUT); check('Last bei 3,00 m: Q springt durch null, x = 3,00 m', 'Last bei a = 3,00 m' in t and 'springt' in t and 'x = 3,00 m' in t, t)
        await pg.click('#ab-neu'); check('Neu schätzen: wieder Frage, Last zurück auf 1,5 m', await pg.is_visible('#ab-g') and await pg.evaluate("document.getElementById('ab-a').value")=='1.5')
        await pg.evaluate(SET,['ab-g','2.2']); await pg.click('#ab-los'); t=await pg.evaluate(OUT); check('Schätzung 2,20 m gilt als gut', 'Gut geschätzt' in t, t)
        for i,w in [(1,'Fast.'),(3,'Noch nicht.'),(2,'Richtig.')]:
            await pg.click(f'.ab-wahl:nth-of-type({i})'); t=await pg.inner_text('#abq-out'); n=await pg.evaluate("[...document.querySelectorAll('.ab-wahl')].map(b=>b.getAttribute('aria-pressed'))")
            check(f'Übung, Linie {"ABC"[i-1]}: „{w}“, nur diese gewählt', t.startswith(w) and n.count('true')==1 and n[i-1]=='true', (t,n))
        check('Handy: nichts läuft seitlich über', await pg.evaluate("document.documentElement.scrollWidth<=innerWidth"))
        g=await pg.evaluate("""()=>{abLoesen(false); const c=document.querySelector('#ab-fig svg circle:last-of-type').getBoundingClientRect(), r=document.getElementById('ab-g'), b=r.getBoundingClientRect(); const D=[];
          for(const v of [0,3,6]){ r.value=v; updateAB(); const k=[...document.querySelectorAll('#ab-fig svg circle')].pop().getBoundingClientRect(); D.push(k.x+k.width/2-(b.x+8+(b.width-16)*v/6)); } return D}""")
        check('Regler steht unter der Markierung (höchstens 6 px daneben)', all(abs(d)<=6 for d in g), g)
        for l,h in [('en','Calculus on the beam'),('fr','L’analyse appliquée à la poutre'),('es','El cálculo en la viga')]:
            await pg.evaluate(f"localStorage.setItem('statiq-lang','{l}')"); await pg.goto('about:blank'); await pg.goto(U); await pg.wait_for_timeout(900)
            await pg.click('#ab-los'); await pg.click('.ab-wahl:nth-of-type(1)'); t=await pg.inner_text('#main'); body=await pg.evaluate("document.body.textContent")
            check(f'{l}: Titel übersetzt, keine deutschen Reste', h in body and not any(w in t for w in ['Schätzung','Einzellast','Steigung','Querkraft','Träger','Gerade']), t[:200])
        check('keine Skriptfehler', not errs, errs[:3])
        await br.close()
asyncio.run(main())
sys.exit(1 if fails else 0)
