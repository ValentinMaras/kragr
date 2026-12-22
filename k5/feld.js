// kragr · Eingabefelder benennen (22.12.2026, calc v0.11.58 · size v0.7.58)
// Verknüpft jede sichtbare Beschriftung mit ihrem Feld, damit Vorleseprogramme den Namen nennen und ein Tipp auf die Beschriftung das Feld öffnet.
// aria-labelledby zeigt auf die Beschriftung selbst: stimmt auch nach einem Sprachwechsel. Falsche Werte (aria-invalid) bekommen einen roten Rand.
(function(){
  var D=document, n=0;
  var st=D.createElement('style'); st.textContent='input[aria-invalid="true"],select[aria-invalid="true"]{border-color:#b42318!important;box-shadow:0 0 0 2px rgba(180,35,24,.18)!important}'; D.head.appendChild(st);
  function named(e){ return (e.labels && e.labels.length) || e.getAttribute('aria-label') || e.getAttribute('aria-labelledby') || e.title; }
  function go(){
    D.querySelectorAll('.field input:not([type=hidden]), .field select, .field textarea').forEach(function(e){
      if(named(e)) return; var f=e.closest('.field'), l=f && f.querySelector('label'); if(!l) return;
      if(!l.id) l.id='kl-'+(++n);
      e.setAttribute('aria-labelledby', l.id);
      if(e.id && !l.htmlFor && !l.querySelector('input,select,textarea')) l.htmlFor=e.id;
    });
  }
  var t=0; function soon(){ if(t) return; t=setTimeout(function(){ t=0; go(); }, 120); }
  function start(){ go(); new MutationObserver(soon).observe(D.body,{childList:true,subtree:true}); }
  D.readyState==='loading' ? D.addEventListener('DOMContentLoaded', start) : start();
  window.kragrFelder=go;
})();
