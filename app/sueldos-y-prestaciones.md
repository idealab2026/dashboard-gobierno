---
title: ¿Depende del Estado más de la mitad de los adultos?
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


<article class="ed-paper" id="sueldos-y-prestaciones" lang="es">
<div class="ed-pair ed-head">
<header>
<div class="ed-by"><a href="/visualizaciones.html">Estudios</a><span>Sector público</span><time datetime="2026-12-31">31 de diciembre de 2026</time></div>
<h1>¿Depende del Estado más de la mitad de los adultos?</h1>
<p>Una maestra de un colegio público vive con un mecánico que trabaja en un taller privado. En esa casa entra una nómina pública. ¿Contamos a una persona o a dos?</p>
<p>La respuesta cambia el titular. Entre quienes tienen 20 años o más en España, el <strong>38,6 %</strong> declara un empleo público, una pensión o prejubilación, o una prestación como demandante de empleo. El <strong>60,1 %</strong> vive en un hogar donde al menos alguien cumple uno de esos criterios.</p>
<p>Solo la segunda cifra supera la mitad. Para hablar de dependencia económica tendríamos que conocer además cuánto pesa ese dinero en la renta de cada persona.</p>
</header>
<figure class="ed-chart ed-income" id="ingresos">
<figcaption>¿Quién recibe el ingreso?<span class="ed-fine">España · Personas de 20 años o más · EPA del tercer trimestre de 2026</span></figcaption>
<div aria-live="polite" aria-atomic="true">
<div data-serie="persona">
<div class="ed-inline"><span>La propia persona</span><strong>38,6 %</strong></div>
<span class="ed-rail" aria-hidden="true"><i style="width:38.6147%"></i></span>
<small>15,67 millones</small>
</div>
<div data-serie="hogar">
<div class="ed-inline"><span>Cualquier miembro de su hogar</span><strong>60,1 %</strong></div>
<span class="ed-rail" aria-hidden="true"><i style="width:60.0504%"></i></span>
<small>24,37 millones</small>
</div>
<span class="ed-income-note">8,70 millones de personas más al contar también a quienes conviven con un perceptor.</span>
</div>
<div class="ed-checks" role="group" aria-label="Situaciones incluidas en el gráfico">
<label><input type="checkbox" value="1" checked>Empleo público</label>
<label><input type="checkbox" value="2" checked>Pensión o prejubilación</label>
<label><input type="checkbox" value="4" checked>Demandante con prestación</label>
</div>
<span class="ed-fine">Marca o desmarca situaciones. Cada barra cuenta una sola vez a cada persona. La línea dorada marca la mitad.</span>
</figure>
</div>
<section class="ed-pair">
<div>
<h2>¿Qué pasa si contamos desde los 18 años?</h2>
<p>La encuesta agrupa las edades de 16 a 19 años. Podemos acotar el resultado sin suponer que un joven de 16 años cobra lo mismo que uno de 19. Incluso en los dos extremos posibles, la proporción individual queda entre el <strong>36,7 % y el 38,7 %</strong>. Si incluimos a quienes conviven con un perceptor, queda entre el <strong>58,3 % y el 60,9 %</strong>.</p>
<p>Son límites por el modo de agrupar las edades, con los tres criterios activados. El error de muestreo y las ayudas que la encuesta no identifica quedan fuera de ese cálculo.</p>
<h3>Qué se puede afirmar</h3>
<p>Recibir una pensión de viudedad es compatible con tener otros ingresos. Una nómina pública remunera un trabajo. La EPA tampoco identifica siempre al pagador de cada pensión o prejubilación, que puede ser privada. Y no permite aislar con estos campos todas las becas, rentas mínimas o ayudas de vivienda.</p>
<p>Por eso, <strong>la EPA no demuestra que la mayoría de los adultos dependa del Estado</strong>. Sí permite ver hasta dónde llegan estas tres fuentes de ingresos en los hogares españoles.</p>
<details class="ed-details">
<summary>Cómo pasamos de tres recuentos a 15,67 millones de personas</summary>
<p>Usamos los 95.932 registros de 20 años o más en viviendas familiares y sumamos los pesos individuales (FACTOREL). La población estimada es de 40.586.539 personas. Identificamos a los asalariados públicos en el empleo principal o secundario (SITU o SITPLU = 07), a quienes declaran una pensión o ingresos de prejubilación (SIDI1, SIDI2 o SIDI3 = 02 o 05) y a los inscritos como demandantes que reciben una prestación (OFEMP = 1, pregunta de 16 a 74 años).</p>
<p>Estimamos 3.770.107 personas con empleo público, 10.305.386 con pensión o prejubilación y 1.734.616 demandantes con prestación. Al descontar 137.739 coincidencias entre los tres grupos quedan 15.672.370 personas. Las cifras se muestran redondeadas a la unidad.</p>
<span class="ed-calc">15.672.370 ÷ 40.586.539 × 100 = 38,61 %</span>
<p>Para la segunda barra marcamos el hogar (NVIVI) si cumple el criterio alguien de 16 años o más. Volvemos a sumar los pesos individuales de sus miembros de 20 o más años. Así obtenemos 24.372.368 personas. Ambas barras tienen el mismo denominador y la segunda incluye a la primera.</p>
</details>
<details class="ed-details">
<summary>Cómo calculamos los límites para mayores de edad</summary>
<p>Llamamos A al número de personas que cumplen el criterio entre los 40,587 millones de 20 años o más (B). Entre los 2,165 millones de 16 a 19 años (Y), cumplen el criterio X personas. Para el recuento individual X vale 45.995 y para el del hogar, 927.846.</p>
<p>El mínimo asigna 18 o 19 años solo a quienes no lo cumplen. El máximo asigna esas edades solo a quienes sí lo cumplen. Usamos los pesos sin redondear y expresamos los resultados en porcentaje.</p>
<span class="ed-calc">Mínimo = A / (B + Y − X) · Máximo = (A + X) / (B + X)</span>
</details>
</div>
<div>
<h2>¿Dónde queda España en la OCDE?</h2>
<p>En 2023 España ocupaba el <strong>8.º puesto de 37</strong> en prestaciones monetarias públicas sobre el PIB y el <strong>19.º de 33</strong> en empleo de las administraciones sobre el empleo total. Elegimos 2023 porque permite incluir a más países en la comparación laboral que 2024.</p>
<figure class="ed-chart ed-rank" id="ranking">
<figcaption>Dos formas de comparar el sector público</figcaption>
<label>Indicador y año<select>
<option value="prestaciones2023">Prestaciones en dinero · % del PIB · 2023</option>
<option value="prestaciones2024">Prestaciones en dinero · % del PIB · 2024</option>
<option value="prestaciones2025">Prestaciones en dinero · % del PIB · 2025</option>
<option value="empleo2023">Empleo público · % del empleo · 2023</option>
<option value="empleo2024">Empleo público · % del empleo · 2024</option>
</select></label>
<output class="ed-position" aria-live="polite">España ocupa el puesto 8 de 37 con un 16,82 %.</output>
<ol class="ed-list" id="lista-ocde" aria-label="Países de la OCDE ordenados de mayor a menor"></ol>
<span class="ed-scope"></span>
<button type="button" aria-controls="lista-ocde" aria-expanded="false">Ver los 37 países</button>
</figure>
<p>La primera serie mide dinero e incluye pensiones, pero excluye los servicios en especie, como una consulta médica. La segunda mide empleo en las administraciones públicas, con un perímetro distinto al del sector público de la EPA. Sumar ambos porcentajes mezclaría euros y puestos de trabajo.</p>
<p>Las tablas internacionales consultadas no identifican a las personas que reciben varios pagos. De ahí que presentemos dos clasificaciones y reservemos el recuento individual para España.</p>
</div>
</section>
<section class="ed-sources">
<h2>Fuentes y datos para reproducir el análisis</h2>
<ul>
<li>Fuente primaria · INE, <a href="https://www.ine.es/dyngs/INEbase/es/operacion.htm?c=Estadistica_C&amp;cid=1254736176918&amp;idp=1254735976595&amp;menu=resultados&amp;secc=1254736030639">microdatos de la EPA y diccionario de variables</a>, <a href="https://www.ine.es/ftp/microdatos/epa/datos_3t26.zip">fichero del tercer trimestre de 2026</a> y <a href="https://www.ine.es/dyngs/Prensa/EPA3T26.htm">resultados oficiales</a>. La elaboración y la fiabilidad de estas estimaciones son responsabilidad exclusiva de IDEA LAB.</li>
<li>OCDE · <a href="https://sdmx.oecd.org/public/rest/data/OECD.SDD.NAD,DSD_NAAG_VI@DF_NAAG_EXP,/A..D62S13..PT_B1GQ.?startPeriod=2023&amp;format=csvfilewithlabels">Prestaciones monetarias de las administraciones, D62 del sector S13 (CSV)</a> y <a href="https://sdmx.oecd.org/public/rest/data/OECD.GOV.GIP,DSD_GOV@DF_GOV_EMPPS_REP_YU,1.0/A..EMPG.PT_EMP.S13..?startPeriod=2023&amp;format=csvfilewithlabels">empleo de las administraciones sobre el empleo total (CSV)</a>.</li>
<li>IDEA LAB · <a href="https://github.com/idealab2026/dashboard-gobierno/blob/main/scripts/epa_ingresos.py">Código de cálculo</a> · <a href="./data/epa-ingresos.csv" download="epa-ingresos.csv">Agregados de la EPA en CSV</a> · <a href="./data/ocde-empleo-prestaciones.csv" download="ocde-empleo-prestaciones.csv">Datos de los 38 miembros de la OCDE en CSV</a>. Orden descendente, sin imputar ausencias. Las posiciones se calculan antes del redondeo.</li>
</ul>
</section>
<div class="ed-related"><a href="/visualizaciones.html">Volver a Estudios</a><a href="/paro-y-vacantes.html">¿Por qué cuesta contratar con un 10,3 % de paro?</a></div>
</article>

```js
import {countryChart, incomeChart} from "./components/estudios-laborales.js";
const members = await FileAttachment("./data/ocde-empleo-prestaciones.csv").csv();
countryChart(document.getElementById("ranking"), members);
```

```js
const epa = await FileAttachment("./data/epa-ingresos.csv").csv();
incomeChart(document.getElementById("ingresos"), epa);
```
