---
title: ¿Por qué cuesta contratar con un 10,3 % de paro?
theme: light
sidebar: false
toc: false
footer: IDEA LAB · Investigación y divulgación independiente
---

<link rel="stylesheet" href="./components/estudios-laborales.css">

<style>
/* Cabecera V3: producto primero, afiliación corporativa única y menús compactos. */
.idealab-nav {
  position: sticky; top: 0; z-index: 1100;
  display: flex; flex-direction: row; align-items: center; justify-content: space-between;
  flex-wrap: nowrap; gap: 18px; min-height: 66px; padding: 10px 14px;
  background: rgba(255,255,255,.98); border-bottom: 1px solid #e2e8f0;
  box-shadow: 0 1px 5px rgba(11,36,71,.04);
}
.il-header-identity {display:inline-flex;flex-direction:row;align-items:center;gap:10px;min-width:0;flex:none;white-space:nowrap;}
.idealab-nav .idealab-brand {
  display:inline-flex;align-items:center;flex:none;
  color:#0b2447!important;font-family:Georgia,serif;
  font-weight:800;letter-spacing:-.025em;font-size:clamp(1.06rem,1.35vw,1.28rem);
  white-space:nowrap;text-decoration:none!important;line-height:1.1;
}
.il-parent-brand {
  display:inline-flex;align-items:center;gap:5px;max-width:100%;
  color:#607189!important;text-decoration:none!important;
  font-family:system-ui,-apple-system,sans-serif;font-size:.67rem;
  font-weight:600;letter-spacing:0;line-height:1.2;
}
.il-parent-brand span {white-space:nowrap;}
.il-parent-brand .idealab-brand-logo {
  width:72px;height:auto;max-width:72px;aspect-ratio:660/156;
}
.il-parent-brand:hover {color:#0b2447!important;}
.idealab-nav .idealab-nav-links {
  min-width:0;width:auto;flex:1;display:flex;align-items:center;justify-content:flex-end;
  gap:clamp(8px,1.15vw,18px);flex-wrap:nowrap;overflow:visible;
  white-space:nowrap;padding:0;
}
.idealab-nav .idealab-nav-links > a,
.idealab-nav .idealab-nav-links > details > summary {
  color:#44566d!important;text-decoration:none!important;font-family:system-ui,-apple-system,sans-serif;
  font-size:.80rem;font-weight:650;line-height:1.3;white-space:nowrap;
}
.idealab-nav .idealab-nav-links > a:hover,
.idealab-nav .idealab-nav-links > details > summary:hover {color:#0b2447!important;}
.idealab-nav .idealab-nav-links .idealab-nav-priority {color:#0b2447!important;font-weight:750!important;}
.idealab-nav .idealab-nav-links a.is-active {color:#0b2447!important;font-weight:800!important;}
.idealab-nav :is(.idealab-nav-areas,.il-nav-more) {position:relative;font-family:system-ui,-apple-system,sans-serif;}
.idealab-nav :is(.idealab-nav-areas,.il-nav-more) > summary {
  list-style:none;cursor:pointer;display:inline-flex;align-items:center;gap:4px;min-height:32px;
}
.idealab-nav :is(.idealab-nav-areas,.il-nav-more) > summary::-webkit-details-marker {display:none;}
.idealab-nav :is(.idealab-nav-areas,.il-nav-more) > summary::after {content:"▾";font-size:.7rem;color:#718096;}
.idealab-nav :is(.idealab-nav-areas,.il-nav-more)[open] > summary::after {content:"▴";}
.idealab-nav :is(.idealab-nav-areas-panel,.il-nav-more-panel) {
  position:absolute;top:calc(100% + 10px);z-index:1200;
  min-width:178px;display:grid;gap:2px;padding:8px;background:#fff;
  border:1px solid #dce3eb;border-radius:10px;box-shadow:0 14px 32px rgba(11,36,71,.13);
}
.idealab-nav .idealab-nav-areas-panel {left:0;min-width:218px;}
.idealab-nav .idealab-nav-areas-panel .il-areas-overview {font-weight:800!important;color:#0b2447!important;border-bottom:1px solid #e2e8f0;border-radius:0;padding-bottom:11px;margin-bottom:3px;}
.idealab-nav .il-nav-more-panel {right:0;}
.idealab-nav :is(.idealab-nav-areas-panel,.il-nav-more-panel) a {
  display:block;padding:9px 10px;min-height:20px;border-radius:6px;white-space:nowrap;
  font-size:.79rem!important;font-weight:600!important;color:#314863!important;text-decoration:none!important;
}
.idealab-nav :is(.idealab-nav-areas-panel,.il-nav-more-panel) a:hover {background:#f3f6f9;}
.idealab-nav a:focus-visible,
.idealab-nav summary:focus-visible {outline:2px solid #b89b5e;outline-offset:3px;}
@media (max-width:1100px) {
  .idealab-nav {
    position:sticky!important;display:flex!important;flex-direction:row!important;
    align-items:center!important;justify-content:space-between!important;flex-wrap:nowrap!important;
    gap:7px!important;min-height:56px!important;padding:7px 9px!important;
  }
  .idealab-nav .idealab-nav-links {display:contents!important;}
  .idealab-nav .idealab-nav-links > :not(.idealab-nav-priority) {display:none!important;}
  .idealab-nav .idealab-nav-links .idealab-nav-priority {
    display:inline-flex!important;flex:none;align-items:center;justify-content:center;
    min-height:38px;margin-left:auto;padding:0 9px;border-radius:8px;
    border:1px solid #dbe3ec;background:#f7f9fc;
    font-size:.72rem!important;font-weight:750!important;
  }
  .idealab-nav .idealab-nav-mobile {display:block!important;position:relative;flex:none;}
  .idealab-nav .idealab-nav-mobile > summary {
    display:inline-flex;align-items:center;gap:6px;min-height:38px;padding:0 11px;
    list-style:none;cursor:pointer;border-radius:8px;background:#0b2447;
    color:#fff;font-family:system-ui,-apple-system,sans-serif;font-size:.78rem;font-weight:700;
  }
  .idealab-nav .idealab-nav-mobile > summary::-webkit-details-marker {display:none;}
  .idealab-nav .idealab-nav-mobile-panel {
    position:absolute;right:0;top:calc(100% + 9px);z-index:1500;
    display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:3px 5px;
    width:min(320px,calc(100vw - 25px));max-height:calc(100dvh - 75px);
    overflow:auto;overscroll-behavior:contain;background:white;
    border:1px solid #dce3eb;border-radius:11px;padding:10px;
    box-shadow:0 16px 32px rgba(11,36,71,.18);
  }
  .idealab-nav .idealab-nav-mobile-panel a {
    display:flex;align-items:center;min-height:38px;padding:8px 9px;
    font-family:system-ui,-apple-system,sans-serif;font-size:.78rem;
    border-radius:7px;color:#203c5b!important;text-decoration:none!important;
    overflow-wrap:anywhere;
  }
  .idealab-nav .idealab-nav-mobile-panel a:hover {background:#f3f6f9;}
  .idealab-nav .idealab-nav-mobile-heading {grid-column:1/-1;}
  .il-parent-brand .idealab-brand-logo {width:67px;}
}
@media (max-width:380px) {
  .idealab-nav .idealab-brand {font-size:.99rem!important;}
  .il-parent-brand span {display:none;}
  .il-parent-brand .idealab-brand-logo {width:68px;}
  .idealab-nav .idealab-nav-links .idealab-nav-priority {font-size:.68rem!important;padding-inline:7px;}
  .idealab-nav .idealab-nav-mobile > summary {padding-inline:8px;}
}


/* Identidad corporativa compacta: una única línea en todos los anchos. */
@media (max-width:1100px) {
  .il-header-identity, .il-site-identity {gap:6px;}
  .il-parent-brand > span, .il-site-parent > span {display:none;}
  .il-parent-brand .idealab-brand-logo, .il-site-parent .il-site-logo {
    display:block;width:28px!important;height:28px!important;max-width:28px;
    aspect-ratio:1!important;object-fit:cover!important;object-position:left center!important;
  }
}
@media (max-width:390px) {
  .il-header-identity, .il-site-identity {gap:4px;}
  .idealab-nav .idealab-brand, .il-site-navigation .il-site-brand {font-size:.95rem!important;}
  .idealab-nav .idealab-nav-links .idealab-nav-priority {font-size:.67rem!important;padding-inline:6px!important;}
  .il-site-navigation .il-site-home {font-size:.70rem!important;padding-inline:7px!important;}
}


/* Desplegables: sin hueco entre el disparador y el panel.
   Así el ratón puede pasar al panel sin disparar el cierre. */
@media (min-width:1101px) and (hover:hover) {
  .idealab-nav .idealab-nav-areas-panel,
  .idealab-nav .il-nav-more-panel {top:100%!important;margin-top:0!important;}
}



/* Corrección global: cabecera clásica restaurada, con versión compacta exclusiva. */
.idealab-nav{position:sticky!important;top:0!important;z-index:1450!important;
 box-sizing:border-box!important;width:100%!important;max-width:100%!important;
 display:flex!important;flex-direction:row!important;align-items:center!important;
 justify-content:space-between!important;flex-wrap:nowrap!important;gap:clamp(8px,1.1vw,18px)!important;
 margin:0!important;padding:10px 14px!important;min-height:62px!important;overflow:visible!important;
 background:rgba(255,255,255,.99)!important;border-bottom:1px solid #e2e8f0!important}
.idealab-nav .il-header-identity{display:flex!important;flex-direction:row!important;align-items:center!important;
 gap:9px!important;flex:0 0 auto!important;min-width:0!important}
.idealab-nav .idealab-nav-links{display:flex!important;align-items:center!important;justify-content:flex-end!important;
 flex:1 1 auto!important;min-width:0!important;width:auto!important;
 flex-wrap:nowrap!important;gap:clamp(7px,.92vw,17px)!important;white-space:nowrap!important;overflow:visible!important}
.idealab-nav .idealab-nav-links>a,.idealab-nav .idealab-nav-links>details>summary{
 font-size:clamp(.69rem,.8vw,.79rem)!important;white-space:nowrap!important}
.idealab-nav .idealab-nav-areas>.idealab-nav-areas-panel,
.idealab-nav .il-nav-more>.il-nav-more-panel{
 display:none!important;top:100%!important;margin:0!important;max-width:calc(100vw - 24px)!important;
 box-sizing:border-box!important}
.idealab-nav .idealab-nav-areas[open]>.idealab-nav-areas-panel,
.idealab-nav .il-nav-more[open]>.il-nav-more-panel{display:grid!important}
.idealab-nav .idealab-nav-mobile,
.idealab-nav .idealab-nav-mobile>.idealab-nav-mobile-panel{display:none!important}
@media(max-width:1279px){
 .idealab-nav{min-height:55px!important;gap:8px!important;padding:8px 11px!important}
 .idealab-nav .idealab-nav-links{display:none!important}
 .idealab-nav .il-header-identity{flex:0 1 auto!important;max-width:calc(100% - 110px)!important;
  min-width:0!important;overflow:hidden!important;gap:6px!important}
 .idealab-nav .idealab-brand{flex:0 1 auto!important;min-width:0!important;max-width:100%!important;
  overflow:hidden!important;text-overflow:ellipsis!important;white-space:nowrap!important}
 .idealab-nav .il-parent-brand>span{display:none!important}
 .idealab-nav .il-parent-brand .idealab-brand-logo{
  display:block!important;width:28px!important;height:28px!important;max-width:28px!important;
  aspect-ratio:1!important;object-fit:cover!important;object-position:left center!important}
 .idealab-nav .idealab-nav-mobile{display:block!important;position:relative!important;
  flex:0 0 auto!important;margin:0 0 0 auto!important}
 .idealab-nav .idealab-nav-mobile>summary{
  display:inline-flex!important;align-items:center!important;gap:6px!important;min-height:38px!important;
  padding:7px 11px!important;list-style:none!important;cursor:pointer!important;
  background:#0b2447!important;color:#fff!important;border-radius:7px!important;
  font:750 .78rem/1.2 system-ui,sans-serif!important}
 .idealab-nav .idealab-nav-mobile>.idealab-nav-mobile-panel{
  display:none!important;position:absolute!important;right:0!important;left:auto!important;
  top:calc(100% + 7px)!important;z-index:1700!important;
  width:min(345px,calc(100vw - 22px))!important;max-width:calc(100vw - 22px)!important;
  max-height:min(72dvh,620px)!important;overflow-y:auto!important;overscroll-behavior:contain!important;
  box-sizing:border-box!important;margin:0!important;padding:10px!important;
  grid-template-columns:repeat(2,minmax(0,1fr))!important;gap:4px!important;
  border-radius:10px!important;background:white!important;border:1px solid #dce3eb!important;
  box-shadow:0 16px 34px rgba(11,36,71,.19)!important}
 .idealab-nav .idealab-nav-mobile[open]>.idealab-nav-mobile-panel{display:grid!important}
 .idealab-nav .idealab-nav-mobile-panel a{display:flex!important;align-items:center!important;min-width:0!important;
  min-height:38px!important;padding:8px!important;font:650 .75rem/1.35 system-ui,sans-serif!important;
  white-space:normal!important;overflow-wrap:anywhere!important;color:#203c5b!important;
  text-decoration:none!important;border-radius:6px!important}
 .idealab-nav .idealab-nav-mobile-panel a[aria-current="page"]{
  color:#0b2447!important;font-weight:850!important;background:#eef4fa!important}
 .idealab-nav .idealab-nav-mobile-heading{grid-column:1/-1!important}
}
@media(max-width:470px){
 .idealab-nav .idealab-nav-mobile-panel{grid-template-columns:1fr!important}
 .idealab-nav .idealab-nav-mobile-heading{grid-column:1!important}
}


/* Elecciones 29N visible en cabeceras anchas; siempre disponible en Más y móvil. */
@media(max-width:1599px){.idealab-nav .idealab-nav-election{display:none!important}}



/* Títulos principales: ancho real completo, una línea y escala adaptativa.
   El ajuste exacto por medición está en one-line-headings.js. */
:is(.observablehq,#observablehq-main) :is(
 .il-compact-intro h1,
 #mapa-dinero .il-spotlight-top h2,
 .section-header h2,
 .il-quick-spending h2,
 .metric-group-title,
 .pf-hero h1,
 .pf-section-heading h2,
 .il-admin-intro h1,
 .il-finder-hero h1,
 .il-visual-intro h1,
 .il-gallery-intro h1,
 .il-29n-hero h1,
 .il-29n-section-title,
 .il-about h1,
 .il-about section > h2
),
:is(#observablehq-main,.observablehq) > :is(h1,h2,h3) {
 box-sizing:border-box!important;width:100%!important;max-width:none!important;min-width:0!important;
 white-space:nowrap!important;text-wrap:nowrap!important;
 overflow-wrap:normal!important;word-break:normal!important;
 text-align:left!important
}

</style>

<nav class="idealab-nav" aria-label="Navegación de España en Datos">
  <div class="il-header-identity">
    <a class="idealab-brand" href="/" aria-label="España en Datos, inicio">España en Datos</a>
    <a class="il-parent-brand" href="https://idealab2026.github.io/" aria-label="UN PRODUCTO DE IDEA LAB · Visitar la web corporativa">
      <span>Un producto de</span><img class="idealab-brand-logo" src="./logo-idea-lab.svg" alt="IDEA LAB" width="72" height="17" />
    </a>
  </div>
  <div class="idealab-nav-links">
    <a class="idealab-nav-priority" href="/#mapa-dinero">Mapa del dinero</a>
    <a class="is-active" aria-current="page" href="/visualizaciones.html">Estudios</a>
    <details class="idealab-nav-areas">
      <summary>Áreas temáticas</summary>
      <div class="idealab-nav-areas-panel">
        <a class="il-areas-overview" href="/#resumen">España en un minuto</a>
        <a href="/#economia">Economía</a>
        <a href="/#empleo">Empleo</a>
        <a href="/#vivienda">Vivienda</a>
        <a href="/#estado">Sector público</a>
        <a href="/#pensiones">Pensiones</a>
        <a href="/#sociedad">Sociedad</a>
        <a href="/#mundo">Mundo</a>
      </div>
    </details>
    <a href="/finanzas-publicas.html">Finanzas públicas</a>
    <a href="/buscador-partidas.html">Buscar partidas</a>
    <a href="/administraciones.html">Administraciones</a>
    <a class="idealab-nav-election" href="/elecciones-29n.html">Elecciones 29N</a>
    <details class="il-nav-more">
      <summary>Más</summary>
      <div class="il-nav-more-panel">
        <a href="/elecciones-29n.html">Elecciones 29N</a>
        <a href="/metodologia.html">Metodología</a>
        <a href="/actualizaciones.html">Actualizaciones</a>
        <a href="/quienes-somos.html">Quiénes somos</a>
        <a href="https://x.com/LARREALIDAD" target="_blank" rel="noopener noreferrer">Canal en X ↗</a>
      </div>
    </details>
  </div>
  <details class="idealab-nav-mobile">
    <summary aria-label="Abrir menú de navegación">Menú <span aria-hidden="true">☰</span></summary>
    <div class="idealab-nav-mobile-panel">
      <a href="/">Inicio</a>
      <a href="/#mapa-dinero">Mapa del dinero</a>
      <a aria-current="page" href="/visualizaciones.html">Estudios</a>
      <a href="/finanzas-publicas.html">Finanzas públicas</a>
      <a href="/buscador-partidas.html">Buscar partidas</a>
      <a href="/administraciones.html">Administraciones</a>
      <div class="idealab-nav-mobile-heading">Áreas temáticas</div>
      <a class="il-areas-overview" href="/#resumen">España en un minuto</a>
      <a href="/#economia">Economía</a>
      <a href="/#empleo">Empleo</a>
      <a href="/#vivienda">Vivienda</a>
      <a href="/#estado">Sector público</a>
      <a href="/#pensiones">Pensiones</a>
      <a href="/#sociedad">Sociedad</a>
      <a href="/#mundo">Mundo</a>
      <div class="idealab-nav-mobile-heading">Más información</div>
      <a href="/elecciones-29n.html">Elecciones 29N</a>
      <a href="/metodologia.html">Metodología</a>
      <a href="/actualizaciones.html">Actualizaciones</a>
      <a href="/quienes-somos.html">Quiénes somos</a>
      <a href="https://x.com/LARREALIDAD" target="_blank" rel="noopener noreferrer">Canal en X ↗</a>
    </div>
  </details>
</nav>

```js
import {enableOneLineHeadings} from "./components/one-line-headings.js";
enableOneLineHeadings();
// Cabecera de navegación clásica: solo clic, cierre fuera y con Escape.
const navHeader=document.querySelector(".idealab-nav");
if(navHeader){
  const dropdowns=[...navHeader.querySelectorAll("details")];
  const closeExcept=other=>dropdowns.forEach(item=>{if(item!==other)item.open=false;});
  dropdowns.forEach(item=>{
    item.addEventListener("toggle",()=>{if(item.open)closeExcept(item);});
    item.querySelectorAll("a").forEach(a=>a.addEventListener("click",()=>item.open=false));
  });
  document.addEventListener("pointerdown",event=>{
    if(!navHeader.contains(event.target))closeExcept(null);
  });
  document.addEventListener("keydown",event=>{
    if(event.key==="Escape")closeExcept(null);
  });
  window.matchMedia("(min-width:1280px)").addEventListener("change",()=>closeExcept(null));
}
if(new URLSearchParams(window.location.search).has("nav-qa")){
  const nav=document.querySelector(".idealab-nav");
  const mobile=window.matchMedia("(max-width:1279px)").matches;
  const item=nav?.querySelector(mobile?".idealab-nav-mobile":".il-nav-more");
  item?.querySelector("summary")?.click();
  requestAnimationFrame(()=>{
    const panel=item?.querySelector(mobile?".idealab-nav-mobile-panel":".il-nav-more-panel");
    const a=nav?.querySelector(".idealab-brand")?.getBoundingClientRect();
    const b=item?.querySelector("summary")?.getBoundingClientRect();
    const p=panel?.getBoundingClientRect();
    const errors=[];
    if(!item?.open)errors.push("cerrado");
    if(!panel||getComputedStyle(panel).display!=="grid")errors.push("panel-no-visible");
    if(!a||!b||a.right>b.left-3)errors.push("logo-solapado");
    if(!p||!b||p.top<b.bottom-2)errors.push("panel-encima");
    if(!p||p.left<0||p.right>window.innerWidth+1)errors.push("panel-desbordado");
    if(mobile&&getComputedStyle(nav.querySelector(".idealab-nav-links")).display!=="none")errors.push("nav-duplicada");
    if(!mobile&&getComputedStyle(nav.querySelector(".idealab-nav-mobile")).display!=="none")errors.push("mobile-en-desktop");
    const out=document.createElement("div");out.id="il-atlas-nav-qa";
    out.dataset.status=errors.length?"fail":"ok";
    out.textContent=errors.length?"NAV_QA_FAIL "+errors.join(","):"NAV_QA_OK";
    document.body.append(out);
  });
}
```


<article class="ed-paper" id="paro-y-vacantes" lang="es">
<div class="ed-pair ed-head">
<header>
<div class="ed-by"><a href="/visualizaciones.html">Estudios</a><span>Empleo y salarios</span><time datetime="2026-12-31">31 de diciembre de 2026</time></div>
<h1>¿Por qué cuesta contratar con un 10,3 % de paro?</h1>
<p>Una cuadrilla necesita un albañil con experiencia para empezar el lunes. A cien kilómetros hay una persona en paro que podría aprender el oficio. Para que la contratación salga adelante, alguien tendrá que asumir el tiempo de formación, el viaje o el coste de mudarse. El sueldo también cuenta.</p>
<p>En octubre, España tenía la <strong>segunda tasa de paro más alta</strong> entre los 32 países de la OCDE con dato. En el cuarto trimestre, el <strong>48,3 % de las empresas</strong> encuestadas por el Banco de España señaló que la disponibilidad de mano de obra limitaba su actividad.</p>
<p>Una estadística pregunta a personas y la otra a empresas. Ninguna de las dos nos dice por sí sola qué oferta habría conseguido cubrir el puesto.</p>
<a href="#simulador">Probar el simulador de cotizaciones</a>
</header>
<figure class="ed-chart ed-rank" id="ranking">
<figcaption>El paro en la OCDE<span class="ed-fine">Porcentaje de la población activa de 15 años o más · Serie desestacionalizada</span></figcaption>
<label>Periodo<select>
<option value="paroOct26">Octubre de 2026</option>
<option value="paro3T26">Tercer trimestre de 2026</option>
<option value="paro2T26">Segundo trimestre de 2026</option>
</select></label>
<output class="ed-position" aria-live="polite">España ocupa el puesto 2 de 32 con un 10,3 %.</output>
<ol class="ed-list" id="lista-ocde" aria-label="Tasas de paro de mayor a menor"></ol>
<span class="ed-scope"></span>
<button type="button" aria-controls="lista-ocde" aria-expanded="false">Ver los 32 países</button>
<div class="ed-adjacent"><strong>5,0 %</strong><span>Paro en el conjunto de la OCDE en los tres periodos. En octubre España superaba el doble de esa tasa.</span></div>
</figure>
</div>
<section class="ed-pair">
<div>
<h2>Una vacante tiene oficio, lugar y fecha</h2>
<p>En el tercer trimestre de 2026 la EPA estimó 2.591.200 personas paradas en España. Al dividirlas entre 25.443.800 personas activas se obtiene un <strong>10,18 %</strong>. Es el dato trimestral nacional. Para ordenar países usamos la serie armonizada de la OCDE del boletín de diciembre.</p>
<p>Ese mismo trimestre el INE registró <strong>154.420 vacantes</strong> en industria, construcción y servicios. De ellas, 8.531 correspondían a la construcción. El 48,3 % de la encuesta empresarial del trimestre siguiente mide una dificultad declarada. Una empresa puede señalarla incluso si logra cubrir su vacante tras buscar durante semanas.</p>
</div>
<div>
<h2>¿Bastaría con ofrecer más?</h2>
<p>El SEPE identifica diferencias entre provincias incluso para un mismo oficio. Destaca la experiencia, las competencias, las condiciones laborales y la movilidad. Un pequeño taller puede competir con un horario estable o formando a un aprendiz. Una subida salarial puede compensar un desplazamiento que antes salía demasiado caro.</p>
<p>En una campaña agrícola importa también si hay alojamiento cerca de la finca y cuántas semanas durará el contrato. La estadística de vacantes citada excluye la agricultura. Tampoco podemos atribuir el porcentaje del Banco de España específicamente a los autónomos.</p>
</div>
</section>
<section class="ed-pair" id="nomina">
<div>
<h2>La parte de la nómina que paga la empresa</h2>
<p>Por un trabajador de la construcción que cobra <strong>2.000 € brutos</strong> al mes, la empresa del ejemplo paga otros 747 € de cotización. Entre salario y cuota, la empresa paga 2.747 €. El modelo oficial de nómina ya exige informar de la aportación empresarial, aunque esa cantidad no se descuente del bruto del trabajador.</p>
<p>Imaginemos que el tipo empresarial baja cinco puntos, del 37,35 % al 32,35 %. Con el sueldo anterior, la empresa ahorraría 100 €. Si dedica todo el margen a mejorar la oferta y mantiene el mismo coste, el bruto sube <strong>75,56 € al mes</strong>. Los otros 24,44 € pagan la cotización empresarial sobre el aumento.</p>
<span class="ed-calc">Nuevo bruto = 2.747 € ÷ 1,3235 = 2.075,56 €</span>
<p>Es una simulación. El trabajador seguiría pagando sus cuotas y el IRPF, de modo que el ingreso en cuenta sería distinto. La empresa también podría conservar el ahorro o destinarlo a contratar. El reparto depende de la negociación y de la competencia por ese oficio.</p>
<p>Si la recaudación cae, queda una decisión pública por resolver. ¿Se financiarían las prestaciones con otros impuestos, con deuda o con cambios en el gasto? Esta cuenta no predice cuánto empleo se crearía ni si la medida se financiaría sola.</p>
<details class="ed-details">
<summary>Tipos aplicados y fórmula del simulador</summary>
<p>Contrato indefinido del Régimen General en 2026. Suponemos doce mensualidades con extras prorrateadas y una base igual al bruto, sin bonificaciones, horas extra ni topes vinculantes. La empresa aporta el 23,60 % por contingencias comunes, el 5,50 % por desempleo, el 0,75 % por el mecanismo de equidad intergeneracional, el 0,60 % por formación y el 0,20 % al FOGASA.</p>
<p>Sumamos una prima profesional del 6,70 % para los oficios de obra del ejemplo o del 1,50 % para trabajos exclusivos de oficina cuando proceda esa tarifa. Solo computamos bruto y cuota empresarial. Quedan fuera otros costes, como herramientas, desplazamientos y aportaciones a planes de pensiones de convenio.</p>
<p>Si B es el bruto, t el tipo inicial, d la rebaja y p la fracción del ahorro inicial que se destina a la nómina, expresados los tres últimos en tanto por uno, el incremento bruto es B × d × p / (1 + t − d). El ahorro que conserva la empresa es B × d × (1 − p). Redondeamos al final.</p>
</details>
</div>
<figure class="ed-chart ed-pay" id="simulador">
<figcaption>¿Cuánto podría subir el bruto?<span class="ed-fine">Escenario hipotético · Euros por mes con pagas prorrateadas</span></figcaption>
<div class="ed-controls">
<label>Ocupación<select name="prima"><option value="6.7">Oficio de construcción</option><option value="1.5">Trabajo de oficina</option></select></label>
<label>Salario bruto inicial<br><output data-valor="bruto">2.000,00 €</output><input type="range" name="bruto" min="2000" max="4000" step="50" value="2000"></label>
<label>Rebaja de la cuota empresarial<br><output data-valor="puntos">5 puntos</output><input type="range" name="puntos" min="0" max="10" value="5"></label>
<label>Ahorro dedicado a la nómina<br><output data-valor="traslado">100 %</output><input type="range" name="traslado" min="0" max="100" step="5" value="100"></label>
</div>
<div class="ed-payoff" aria-live="polite">El bruto sube <b data-valor="aumento">75,56 €</b> y la empresa ahorra <b data-valor="ahorro">0,00 €</b> al mes.</div>
<div class="ed-inline"><strong>Antes</strong><strong data-valor="coste">2.747,00 €</strong></div>
<div class="ed-bill" aria-hidden="true"><i style="width:72.81%"></i><i style="width:27.19%"></i></div>
<div class="ed-inline ed-bill-label"><span>Bruto<br><b data-valor="bruto">2.000,00 €</b></span><span>Empresa · <span data-valor="tipo">37,35 %</span><br><b data-valor="cuota">747,00 €</b></span></div>
<div class="ed-inline"><strong>Después</strong><strong data-valor="costeFinal">2.747,00 €</strong></div>
<div class="ed-bill" aria-hidden="true"><i style="width:75.56%"></i><i style="width:24.44%"></i></div>
<div class="ed-inline ed-bill-label"><span>Bruto<br><b data-valor="final">2.075,56 €</b></span><span>Empresa · <span data-valor="nuevo">32,35 %</span><br><b data-valor="cuotaFinal">671,44 €</b></span></div>
<button type="button">Restablecer ejemplo</button>
<span class="ed-fine">El verde representa el salario bruto y el dorado, la cuota de la empresa. Si la empresa conserva parte del ahorro, la zona gris muestra cuánto se reduce su coste.</span>
</figure>
</section>
<section class="ed-sources">
<h2>Fuentes y datos</h2>
<ul>
<li>OCDE · <a href="https://www.oecd.org/content/dam/oecd/en/data/insights/statistical-releases/2026/12/unemployment-rates-oecd-12-2026.pdf#page=4">Tasas de paro, tabla 1 del 10 de diciembre de 2026</a>. <a href="./data/ocde-empleo-prestaciones.csv" download="ocde-empleo-prestaciones.csv">Descargar CSV de los 38 miembros</a>. Orden descendente, empates con igual puesto y ausencias sin imputar. El agregado de la OCDE se muestra por separado.</li>
<li>INE · <a href="https://www.ine.es/dyngs/Prensa/EPA3T26.htm">Encuesta de Población Activa</a> y <a href="https://www.ine.es/dyngs/Prensa/ETCL3T26.htm">Encuesta Trimestral de Coste Laboral</a>, tercer trimestre de 2026.</li>
<li>Banco de España · <a href="https://www.bde.es/f/webbe/GAP/Secciones/SalaPrensa/NotasInformativas/26/presbe2026-118.pdf#page=3">Encuesta sobre la Actividad Empresarial, cuarto trimestre de 2026</a>. SEPE · <a href="https://aniversarioescuelastallertandem.sepe.es/noticia/SEPE/2026/Noviembre/oferta-demanda-empleo-principales-desajustes-causas">Desajustes entre oferta y demanda</a>. Ministerio de Agricultura · <a href="https://www.mapa.gob.es/dam/mapa/contenido/desarrollo-rural/formacion--congresos-y-jornadas/formacion-agro/estrategia/publicaciones/pdf/diagnostico-mano-obra-agraria.pdf#page=71">Empleo agrario y temporalidad</a>.</li>
<li>Seguridad Social · <a href="https://www.seg-social.es/wps/portal/wss/internet/Trabajadores/CotizacionRecaudacionTrabajadores/10721/10957/9932/4315/4316">Tipos de cotización de 2026</a>. BOE · <a href="https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-2548">Tarifa de primas, cuadro II</a> y <a href="https://www.boe.es/diario_boe/txt.php?id=BOE-A-2014-11637">modelo de recibo salarial</a>.</li>
</ul>
</section>
<div class="ed-related"><a href="/visualizaciones.html">Volver a Estudios</a><a href="/sueldos-y-prestaciones.html">¿Depende del Estado más de la mitad de los adultos?</a></div>
</article>

```js
import {countryChart, payChart} from "./components/estudios-laborales.js";
const members = await FileAttachment("./data/ocde-empleo-prestaciones.csv").csv();
countryChart(document.getElementById("ranking"), members);
```

```js
payChart(document.getElementById("simulador"));
```
