// SPDX-License-Identifier: GPL-3.0-only
// Educational implementation of published scoring facts; no original chart reproduced.
export function integer(value,min,max,label){
 if(typeof value!=='number'||!Number.isInteger(value)||value<min||value>max) throw new RangeError(label+' fehlt oder ist ungültig.'); return value;
}
function bool(value,label){if(typeof value!=='boolean') throw new RangeError(label+' fehlt.');return value;}
const sum = p => Object.values(p).reduce((a,b)=>a+b,0);
export function news2(v){
 const af=integer(v.af,0,100,'Atemfrequenz'), spo=integer(v.spo,0,100,'SpO₂'), rr=integer(v.rr,0,350,'Blutdruck'), pulse=integer(v.pulse,0,300,'Puls');
 const oxygen=bool(v.oxygen,'Sauerstoff'), scale=integer(v.scale,1,2,'SpO₂-Skala');
 if(scale===2 && v.confirmed!==true) throw new RangeError('Skala 2 erfordert bestätigte hyperkapnische Ateminsuffizienz und festgelegten Zielbereich.');
 const t=v.temp; if(typeof t!=='number'||!Number.isFinite(t)||t<20||t>45||Math.abs(t*10-Math.round(t*10))>1e-7) throw new RangeError('Temperatur: 20–45 °C, maximal eine Nachkommastelle.');
 if(!['A','C','V','P','U'].includes(v.avpu)) throw new RangeError('Bewusstseinslage fehlt.');
 const points={af:af<=8||af>=25?3:af>=21?2:af<=11?1:0,
 spo:scale===1?(spo<=91?3:spo<=93?2:spo<=95?1:0):(spo<=83?3:spo<=85?2:spo<=87?1:spo<=92||!oxygen?0:spo<=94?1:spo<=96?2:3),
 oxygen:oxygen?2:0,rr:rr<=90||rr>=220?3:rr<=100?2:rr<=110?1:0,
 pulse:pulse<=40||pulse>=131?3:pulse>=111?2:pulse<=50||pulse>=91?1:0,
 avpu:v.avpu==='A'?0:3,temp:t<=35?3:t<=36||t>=38.1&&t<=39?1:t>=39.1?2:0};
 const total=sum(points),single=Object.values(points).includes(3);
 return {points,total,single,risk:total>=7?'hoch':total>=5?'mittel':single?'Einzelwertwarnung':'niedrig'};
}
export function qsofa(v){
 const af=integer(v.af,0,100,'Atemfrequenz'),rr=integer(v.rr,0,350,'Blutdruck'),altered=bool(v.altered,'Bewusstsein');
 const points={af:Number(af>=22),rr:Number(rr<=100),altered:Number(altered)};
 return {points,total:sum(points)};
}
