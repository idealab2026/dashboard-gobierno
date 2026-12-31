// Las estimaciones usan pesos de la EPA y los rankings usan las columnas originales de cada corte.
const fmt = (n, dec = 1) => n.toLocaleString("es-ES", {
  useGrouping: "always", minimumFractionDigits: dec, maximumFractionDigits: dec
});
const pct = (n, dec) => fmt(n, dec) + " %";
const euros = n => fmt(n, 2) + " €";
const el = (tag, text, cls) => {
  const node = document.createElement(tag);
  if (text !== undefined) node.textContent = text;
  if (cls) node.className = cls;
  return node;
};

export function rank(rows, key) {
  const valid = rows.filter(r => r[key] != null && r[key] !== "" && Number.isFinite(+r[key]))
    .sort((a,b) => b[key] - a[key] || a.pais.localeCompare(b.pais,"es"));
  // Igual valor, igual posición. Los huecos en origen se mantienen fuera del ranking.
  return valid.map(r => ({
    ...r, value: +r[key], place: 1 + valid.filter(v => +v[key] > +r[key]).length
  }));
}

export function countryChart(root, rows) {
  const select = root.querySelector("select");
  const list = root.querySelector(".ed-list");
  const toggle = root.querySelector("button");
  let all = false;
  function paint() {
    const key = select.value;
    const series = rank(rows, key);
    const es = series.find(r => r.iso === "ESP");
    const digits = key.startsWith("paro") ? 1 : 2;
    const limit = key.startsWith("paro") ? 12 : key.startsWith("empleo") ? 30 : 22;
    const summary = root.querySelector(".ed-position");
    summary.textContent = "España ocupa el puesto " + es.place + " de " + series.length + " con un " + pct(es.value, digits) + ".";
    const kept = ["ESP", "DEU", "ITA", "PRT", "FRA"];
    const shown = all ? series : series.filter((r,i) => i < 2 || kept.includes(r.iso) || i === series.length - 1);
    list.replaceChildren();
    for (const r of shown) {
      const row = el("li", undefined, r.iso === "ESP" ? "ed-spain" : "");
      const track = el("span", undefined, "ed-rail");
      const fill = el("i");
      fill.style.width = 100 * r.value / limit + "%";
      track.setAttribute("aria-hidden", "true");
      track.append(fill);
      row.append(el("span", r.place + "."), el("span", r.pais), track, el("strong", pct(r.value, digits)));
      list.append(row);
    }
    const missing = rows.filter(r => !series.some(v => v.iso === r.iso)).map(r => r.pais).sort((a,b)=>a.localeCompare(b,"es"));
    root.querySelector(".ed-scope").textContent =
      (all ? "Clasificación completa." : "Selección de países. Se conserva el puesto de cada uno.") +
      (missing.length ? " Sin dato en este corte · " + missing.join(", ") + "." : " Hay datos de los 38 miembros.");
    toggle.textContent = all ? "Volver a la selección" : "Ver los " + series.length + " países";
    toggle.setAttribute("aria-expanded", String(all));
  }
  toggle.addEventListener("click", () => { all = !all; paint(); if (!all) select.focus(); });
  select.addEventListener("change", paint);
  paint();
}

export function incomeChart(root, rows) {
  const inputs = [...root.querySelectorAll("input")];
  const draw = () => {
    const code = inputs.reduce((a,b) => a + (b.checked ? +b.value : 0), 0);
    const group = rows.find(r => +r.edad === 20 && +r.criterios === code);
    for (const key of ["persona","hogar"]) {
      const n = group ? +group[key] : 0;
      const ratio = group ? 100 * n / group.poblacion : 0;
      const target = root.querySelector("[data-serie=" + key + "]");
      target.querySelector("i").style.width = ratio + "%";
      target.querySelector("strong").textContent = pct(ratio);
      target.querySelector("small").textContent = fmt(n / 1e6, 2) + " millones";
    }
    root.querySelector(".ed-income-note").textContent = !code
      ? "Marca al menos una situación para ver los resultados."
      : fmt((group.hogar - group.persona) / 1e6, 2) + " millones de personas más al contar también a quienes conviven con un perceptor.";
  };
  inputs.forEach(c => c.addEventListener("change", draw));
  draw();
}

// La parte del ahorro que se destina al salario financia también la cuota del nuevo bruto.
export function payroll(bruto, prima, puntos, traslado) {
  const tipo = (23.60 + 5.50 + 0.75 + 0.60 + 0.20 + prima) / 100;
  const nuevo = tipo - puntos / 100;
  const margen = bruto * puntos / 100;
  const aumento = margen * traslado / 100 / (1 + nuevo);
  const final = bruto + aumento;
  return {tipo, nuevo, bruto, final, aumento, cuota: bruto * tipo, cuotaFinal: final * nuevo,
    coste: bruto * (1 + tipo), costeFinal: final * (1 + nuevo)};
}

export function payChart(root) {
  const get = name => root.querySelector('[name="' + name + '"]');
  const set = (name, value) => root.querySelectorAll('[data-valor="' + name + '"]').forEach(n => n.textContent = value);
  function paint() {
    const [bruto, prima, puntos, traslado] = ["bruto","prima","puntos","traslado"].map(n => +get(n).value);
    const r = payroll(bruto, prima, puntos, traslado);
    for (const key of ["bruto","final","cuota","cuotaFinal","coste","costeFinal","aumento"]) set(key, euros(r[key]));
    set("tipo", pct(100*r.tipo, 2));
    set("nuevo", pct(100*r.nuevo, 2));
    set("puntos", fmt(puntos, 0) + (puntos === 1 ? " punto" : " puntos"));
    set("traslado", pct(traslado, 0));
    set("ahorro", euros(Math.max(0, r.coste - r.costeFinal)));
    for (const [i,bar] of [...root.querySelectorAll(".ed-bill")].entries()) {
      bar.children[0].style.width = (100 * (i ? r.final : r.bruto) / r.coste) + "%";
      bar.children[1].style.width = (100 * (i ? r.cuotaFinal : r.cuota) / r.coste) + "%";
    }
  }
  root.addEventListener("input", paint);
  root.querySelector("button").addEventListener("click", () => {
    for (const control of root.querySelectorAll("input")) control.value = control.defaultValue;
    get("prima").selectedIndex = 0;
    paint();
  });
  paint();
}
