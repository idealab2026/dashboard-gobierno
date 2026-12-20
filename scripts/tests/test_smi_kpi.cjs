const fs=require('node:fs');
const assert=require('node:assert/strict');
const test=require('node:test');
const path=require('node:path');
const code=fs.readFileSync(path.join(__dirname,'../../app/components/kpi-card.js'),'utf8').replace(/^import .*;\n/gm,'');
const mocks=`const Plot={plot:()=>'<chart>',lineY:()=>'',dot:()=>''}; const htl={html:(strings,...values)=>strings.reduce((a,s,i)=>a+s+(values[i]??''),'')};\n`;
let modulePromise=import('data:text/javascript;base64,'+Buffer.from(mocks+code).toString('base64'));
const row=(indicator_id,year,value)=>({indicator_id,year,value,geo_name:'España',source:'Fuente',status:'official'});
test('la aclaración se muestra solo si el SMI incluye el punto de 2021',async()=>{
 const {KpiCard}=await modulePromise;
 const month='smi_mensual_14_pagas_Total',annual='smi_anual_14_pagas_Total',other='otra_serie';
 const render=(id,data)=>KpiCard(data,{indicatorId:id});
 assert.match(render(month,[row(month,2021,965),row(month,2026,1221)]),/En 2021 el SMI cambió en septiembre/);
 assert.match(render(annual,[row(annual,2021,13510),row(annual,2026,17094)]),/no lo efectivamente percibido/);
 assert.doesNotMatch(render(month,[row(month,2026,1221)]),/En 2021 el SMI/);
 assert.doesNotMatch(render(other,[row(other,2021,965),row(other,2026,1221)]),/En 2021 el SMI/);
});
test('la ficha SMI expone limitaciones y no interpreta 1900 como periodo',async()=>{
 const {KpiCard}=await modulePromise;
 const id='smi_mensual_14_pagas_Total';
 const html=KpiCard([{...row(id,2026,1221),reference_period:'1900'}],{indicatorId:id});
 assert.match(html,/Referencia original 1900, sin interpretación acreditada/);
 assert.match(html,/revisión de prórrogas y derogaciones es parcial/);
 assert.match(html,/public-minimum-wage-smi\.json/);
 assert.match(html,/Boletín Oficial del Estado/);
});
