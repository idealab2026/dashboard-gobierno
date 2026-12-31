const claves = ["privado","con_ingreso","resto"];
const etiquetas = {"20+":"20 años o más","20-64":"20 a 64 años","65+":"65 años o más"};
const formato = (n,k)=>n.toLocaleString("es-ES",{minimumFractionDigits:k,maximumFractionDigits:k});
const millones = n=>formato(n/1e6,2)+" millones";

export function reparto(datos,edad) {
  const filas=datos.filter(f=>edad==="20+" ? f.edad==="20-64" || f.edad==="65+" : f.edad===edad);
  const suma = k=>filas.reduce((s,f)=>s+Number(f[k]),0);
  const total=suma("poblacion");
  if (!(total>0) || Math.abs(claves.reduce((s,k)=>s+suma(k),0)-total)>.001) {
    throw new Error("Los tres grupos de la EPA deben cubrir la población seleccionada");
  }
  return {total,grupos:claves.map(k=>({n:suma(k),pct:100*suma(k)/total}))};
}

export function graficoEmpleo(root,datos) {
  const botonera=root.querySelectorAll("button[data-edad]");
  const barras=root.querySelectorAll(".tb-bar i");
  const filas=root.querySelectorAll(".tb-rows li");
  function mostrar(edad) {
    const {total,grupos}=reparto(datos,edad);
    botonera.forEach(b=>b.setAttribute("aria-pressed",String(b.dataset.edad===edad)));
    root.querySelector(".tb-total").textContent=millones(total)+" de personas de "+etiquetas[edad];
    grupos.forEach(({n,pct},i)=>{
      barras[i].style.width=pct+"%";
      filas[i].querySelector("strong").textContent=formato(pct,1)+" %";
      filas[i].querySelector("small").textContent=n>=1e6?millones(n):formato(n,0)+" personas";
    });
  }
  const escuchas=new AbortController();
  botonera.forEach(b=>b.addEventListener("click",()=>mostrar(b.dataset.edad),{signal:escuchas.signal}));
  mostrar("20+");
  return ()=>escuchas.abort();
}
