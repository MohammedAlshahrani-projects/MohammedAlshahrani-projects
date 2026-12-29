"use strict";
const flights=[
{route:"JED-RUH",scheduled:480,actual:488,status:"operated",seats:180,pax:160},
{route:"RUH-DMM",scheduled:600,actual:625,status:"operated",seats:180,pax:150},
{route:"JED-RUH",scheduled:720,actual:720,status:"cancelled",seats:180,pax:0},
{route:"JED-RUH",scheduled:480,actual:482,status:"operated",seats:180,pax:170}
];
const route=document.querySelector("#route");
const pct=(n,d)=>d ? n/d*100 : null;
const fmt=x=>x===null?"—":x.toFixed(2)+"%";
function render(){const rows=flights.filter(f=>route.value==="all"||f.route===route.value);const ops=rows.filter(f=>f.status==="operated");const otp=pct(ops.filter(f=>f.actual-f.scheduled<15).length,ops.length);const cancel=pct(rows.length-ops.length,rows.length);const load=pct(ops.reduce((n,f)=>n+f.pax,0),ops.reduce((n,f)=>n+f.seats,0));document.querySelector("#scheduled").textContent=rows.length;for(const [key,value] of Object.entries({otp,cancel,load})){document.querySelector("#"+key).textContent=fmt(value);document.querySelector("#"+key+"bar").style.width=(value??0)+"%";}}
route.addEventListener("change",render);render();
document.querySelectorAll("[data-filter]").forEach(button=>button.addEventListener("click",()=>{const selected=button.dataset.filter;document.querySelectorAll("[data-filter]").forEach(b=>{const active=b===button;b.classList.toggle("active",active);b.setAttribute("aria-pressed",String(active));});document.querySelectorAll(".project").forEach(p=>p.hidden=selected!=="all"&&p.dataset.category!==selected);}));
