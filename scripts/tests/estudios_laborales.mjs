import test from "node:test";
import assert from "node:assert/strict";
import {readFileSync} from "node:fs";
import {csvParse} from "d3-dsv";
import {rank,payroll} from "../../app/components/estudios-laborales.js";
const rows = file => csvParse(readFileSync(new URL("../../app/data/"+file+".csv",import.meta.url), "utf8"));

test("Ranking de la OCDE, cobertura y tratamiento de empates", () => {
  const members = rows("ocde-empleo-prestaciones");
  assert.equal(new Set(members.map(r=>r.iso)).size,38);
  for (const [key,size,place] of [["empleo2023",33,19],["empleo2024",26,17],
    ["prestaciones2023",37,8],["prestaciones2024",37,8],["prestaciones2025",32,7],
    ["paroOct26",32,2],["paro3T26",37,2],["paro2T26",38,2]]) {
    const data = rank(members,key);
    assert.equal(data.length,size);
    assert.equal(data.find(r=>r.iso==="ESP").place,place);
    assert.ok(data.every(r=>r.value>0));
  }
  const oct = rank(members,"paroOct26");
  assert.equal(oct[0].iso,"FIN");
  assert.equal(oct[1].value,10.3);
  assert.deepEqual(oct.filter(d=>d.value===8.3).map(d=>d.place),[3,3]);
});

test("Cómputo individual sin duplicados y límites a partir de 18 años", () => {
  const d = rows("epa-ingresos");
  assert.equal(d.length,14);
  const a = d.filter(r=>r.edad==="20"), joven = d.find(r=>r.edad==="16"&&r.criterios==="7");
  const v = mask=>a.find(r=>+r.criterios===mask);
  const all = v(7);
  assert.equal((+v(1).persona + +v(2).persona + +v(4).persona - all.persona).toFixed(2),"137739.32");
  for (const r of d) assert.ok(+r.persona <= +r.hogar && +r.hogar <= +r.poblacion);
  for (const [key,rate,min,max] of [["persona","38.6","36.7","38.7"],["hogar","60.1","58.3","60.9"]]) {
    const n=+all[key],m=+joven[key],b=+all.poblacion;
    assert.equal((100*n/b).toFixed(1),rate);
    assert.equal((100*n/(b + +joven.poblacion - m)).toFixed(1),min);
    assert.equal((100*(n+m)/(b+m)).toFixed(1),max);
  }
});

test("El cambio de base cotiza y el ahorro no se gasta dos veces", () => {
  const ref = payroll(2000,6.7,5,100);
  assert.equal(ref.coste.toFixed(2),"2747.00");
  assert.equal(ref.aumento.toFixed(2),"75.56");
  assert.equal(ref.cuotaFinal.toFixed(2),"671.44");
  for (const bruto of [2000,3550,4000]) for (const prima of [1.5,6.7])
    for (const puntos of [0,5,10]) for (const traslado of [0,35,100]) {
      const r = payroll(bruto,prima,puntos,traslado);
      assert.ok(Math.abs(r.coste-r.costeFinal-bruto*puntos/100*(1-traslado/100)) < 1e-8);
      assert.ok(Math.abs(r.aumento*(1+r.nuevo)-bruto*puntos/100*traslado/100)<1e-8);
    }
});
