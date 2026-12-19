# Trilingual page (EN default, PT/ES selector, localStorage).
PAGINA = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Korean Banchan Planner · ara1962</title>
<style>
:root{--acc:#4ade80;--acc2:#ef4444}
*{box-sizing:border-box}body{margin:0;font-family:system-ui,-apple-system,"Segoe UI",sans-serif;background:radial-gradient(900px 500px at 85% -10%,#4ade8033,transparent),radial-gradient(700px 420px at 0% 110%,#ef444426,transparent),#0b0f17;color:#e8edf5;min-height:100vh}
header{display:flex;flex-wrap:wrap;gap:14px;align-items:center;justify-content:space-between;padding:22px clamp(16px,4vw,44px) 6px}
h1{font-size:clamp(25px,4.4vw,42px);margin:0;letter-spacing:-.02em}h1 .num{color:var(--acc)}
.sub{color:#9fb0c7;margin:6px 0 0;font-size:clamp(14px,2vw,17px)}
.langs{display:flex;gap:6px;background:#141d2d;border:1px solid #26344c;border-radius:999px;padding:5px}
.langs button{border:0;background:transparent;color:#9fb0c7;padding:7px 15px;border-radius:999px;cursor:pointer;font-weight:700}
.langs button.on{background:var(--acc);color:#0b0f17}
main{padding:18px clamp(16px,4vw,44px) 34px;max-width:1180px;margin:0 auto}
.card{background:linear-gradient(160deg,#16202f,#101826);border:1px solid #26344c;border-radius:22px;padding:22px;box-shadow:0 18px 44px #0008}
.hero svg{max-width:100%;height:auto}.hero p{color:var(--acc);font-weight:700;margin:8px 0 0;font-size:17px}
.form{display:grid;gap:14px}
label{display:flex;flex-direction:column;gap:7px;font-size:13px;font-weight:700;color:#9fb0c7;text-transform:uppercase;letter-spacing:.06em}
input,select{background:#0d1420;border:1px solid #2b3c58;color:#e8edf5;border-radius:13px;padding:12px 13px;font-size:16px;width:100%}
.actions{display:flex;flex-wrap:wrap;gap:11px;margin-top:18px}
button.go{background:var(--acc);color:#0b0f17;border:0;border-radius:999px;padding:13px 26px;font-size:16px;font-weight:800;cursor:pointer}
button.ghost{background:transparent;color:var(--acc);border:1.5px solid var(--acc);border-radius:999px;padding:12px 22px;font-size:15px;font-weight:700;cursor:pointer}
.note{margin-top:16px;background:#4ade8014;border:1px solid #4ade8055;border-radius:14px;padding:12px 15px;color:#d7e1ef;font-size:14px}
h2{margin:0 0 14px;font-size:20px}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(158px,1fr));gap:12px}
.stat{background:#0d1420;border:1px solid #26344c;border-radius:16px;padding:14px}.stat b{display:block;font-size:26px;color:var(--acc);word-break:break-word}
.stat span{font-size:12px;color:#9fb0c7;text-transform:uppercase;letter-spacing:.06em;font-weight:700}
.warn{grid-column:1/-1;background:#2a1a12;border:1px solid #b4530955;border-radius:14px;padding:12px 15px;color:#fcd9b8}
footer{padding:0 clamp(16px,4vw,44px) 26px;color:#7286a0;font-size:13px;text-align:center}
.wrap{display:grid;grid-template-columns:1fr;gap:18px}.hero{text-align:center}.form{grid-template-columns:repeat(auto-fit,minmax(170px,1fr))}.stat{border-radius:50%/38%;text-align:center;padding:26px 12px;border:2px solid var(--acc)}.stat:nth-child(2n){border-color:var(--acc2)}
</style></head><body>
<header><div><h1><span class="num">ara1962</span> <span id="t-title"></span></h1><p class="sub" id="t-subtitle"></p></div>
<nav class="langs" aria-label="Language"><button data-lang="en">EN</button><button data-lang="pt">PT</button><button data-lang="es">ES</button></nav></header>
<main><div class="wrap">
<section class="card hero"><svg viewBox="0 0 340 240" width="340" height="240" role="img" aria-label="banchan small bowls"><ellipse cx="170" cy="128" rx="150" ry="86" fill="#0d1a12" stroke="#4ade80" stroke-width="4"/><g><path d="M52 96 a34 26 0 0 0 68 0 z" fill="#12233a" stroke="#ef4444" stroke-width="4"/><ellipse cx="86" cy="92" rx="26" ry="8" fill="#ef4444" opacity="0.85"/></g><g><path d="M136 76 a34 26 0 0 0 68 0 z" fill="#12233a" stroke="#4ade80" stroke-width="4"/><ellipse cx="170" cy="72" rx="26" ry="8" fill="#4ade80" opacity="0.85"/></g><g><path d="M220 96 a34 26 0 0 0 68 0 z" fill="#12233a" stroke="#f59e0b" stroke-width="4"/><ellipse cx="254" cy="92" rx="26" ry="8" fill="#f59e0b" opacity="0.85"/></g><g><path d="M92 156 a30 23 0 0 0 60 0 z" fill="#12233a" stroke="#f8fafc" stroke-width="4"/><ellipse cx="122" cy="152" rx="23" ry="7" fill="#f8fafc" opacity="0.9"/></g><g><path d="M188 156 a30 23 0 0 0 60 0 z" fill="#12233a" stroke="#38bdf8" stroke-width="4"/><ellipse cx="218" cy="152" rx="23" ry="7" fill="#38bdf8" opacity="0.85"/></g><rect x="150" y="196" width="40" height="8" rx="4" fill="#4ade80" opacity="0.6"/></svg><div><p id="t-hero"></p><div class="note" id="t-note"></div></div></section>
<section class="card"><form class="form" id="form"></form>
<div class="actions"><button class="go" id="run"></button><button class="ghost" id="demo"></button></div></section>
</div>
<section class="card" style="margin-top:22px"><h2 id="t-result"></h2><div class="grid" id="out"></div></section>
</main><footer id="t-footer"></footer>
<script>
var I18N={"en": {"title": "Korean Banchan Planner", "subtitle": "Kimchi batch and small bowls for the table", "hero": "Small bowls of banchan around the rice", "run": "Plan the table", "demo": "Load demo", "result": "Kimchi and table plan", "note": "Food safety first: clean jars, submerged kimchi, refrigerate after the room window, discard moldy batches.", "footer": "Local and private · 127.0.0.1 only · zero dependencies", "f_cabbage_kg": "Cabbage (kg)", "f_salt_pct": "Salt (% of cabbage)", "f_ferment_days": "Planned ferment (days)", "f_room_temp_c": "Room temp (°C)", "f_people": "People", "f_banchan_count": "Banchan bowls", "r_cabbage_kg": "Cabbage (kg)", "r_salt_g": "Salt (g)", "r_brine_water_ml": "Brine water (ml)", "r_gochugaru_g": "Gochugaru (g)", "r_garlic_g": "Garlic (g)", "r_ginger_g": "Ginger (g)", "r_fish_sauce_ml": "Fish sauce (ml)", "r_rice_flour_g": "Rice flour (g)", "r_sugar_g": "Sugar (g)", "r_room_window_days": "Room window (days)", "r_banchan_total_g": "Banchan on table (g)", "r_rice_dry_g": "Rice dry (g)", "r_warnings": "Food-safety notes", "w_salt_low": "Salt below 2%: fermentation and safety margins get thin; most recipes stay near 2–3%.", "w_salt_high": "Salt above 3.5%: expect slow ferment and very salty kimchi; rinse well.", "w_warm_room": "Warm room: shorten the room window and refrigerate sooner.", "w_long_room": "Planned days exceed the room window: move to the fridge and let it mature cold.", "w_food_safety": "Keep kimchi submerged and jars clean; discard mold, slime or off smells."}, "pt": {"title": "Korean Banchan Planner", "subtitle": "Lote de kimchi e tigelas pequenas para a mesa", "hero": "Tigelas pequenas de banchan ao redor do arroz", "run": "Planejar a mesa", "demo": "Carregar demo", "result": "Plano de kimchi e mesa", "note": "Segurança alimentar primeiro: potes limpos, kimchi submerso, refrigere após a janela ambiente, descarte lotes com mofo.", "footer": "Local e privado · só 127.0.0.1 · zero dependências", "f_cabbage_kg": "Acelga (kg)", "f_salt_pct": "Sal (% da acelga)", "f_ferment_days": "Fermentação planejada (dias)", "f_room_temp_c": "Temperatura ambiente (°C)", "f_people": "Pessoas", "f_banchan_count": "Tigelas de banchan", "r_cabbage_kg": "Acelga (kg)", "r_salt_g": "Sal (g)", "r_brine_water_ml": "Água da salmoura (ml)", "r_gochugaru_g": "Gochugaru (g)", "r_garlic_g": "Alho (g)", "r_ginger_g": "Gengibre (g)", "r_fish_sauce_ml": "Molho de peixe (ml)", "r_rice_flour_g": "Farinha de arroz (g)", "r_sugar_g": "Açúcar (g)", "r_room_window_days": "Janela ambiente (dias)", "r_banchan_total_g": "Banchan na mesa (g)", "r_rice_dry_g": "Arroz cru (g)", "r_warnings": "Notas de segurança alimentar", "w_salt_low": "Sal abaixo de 2%: margens de fermentação e segurança ficam finas; receitas costumam ficar perto de 2–3%.", "w_salt_high": "Sal acima de 3,5%: fermentação lenta e kimchi muito salgado; enxágue bem.", "w_warm_room": "Ambiente quente: encurte a janela ambiente e refrigere antes.", "w_long_room": "Dias planejados além da janela ambiente: leve à geladeira e mature no frio.", "w_food_safety": "Mantenha o kimchi submerso e os potes limpos; descarte mofo, viscosidade ou cheiro estranho."}, "es": {"title": "Korean Banchan Planner", "subtitle": "Lote de kimchi y cuencos pequeños para la mesa", "hero": "Cuencos pequeños de banchan alrededor del arroz", "run": "Planificar la mesa", "demo": "Cargar demo", "result": "Plan de kimchi y mesa", "note": "Seguridad alimentaria primero: frascos limpios, kimchi sumergido, refrigera tras la ventana ambiente, descarta lotes con moho.", "footer": "Local y privado · solo 127.0.0.1 · cero dependencias", "f_cabbage_kg": "Col (kg)", "f_salt_pct": "Sal (% de la col)", "f_ferment_days": "Fermentación planificada (días)", "f_room_temp_c": "Temperatura ambiente (°C)", "f_people": "Personas", "f_banchan_count": "Cuencos de banchan", "r_cabbage_kg": "Col (kg)", "r_salt_g": "Sal (g)", "r_brine_water_ml": "Agua de salmuera (ml)", "r_gochugaru_g": "Gochugaru (g)", "r_garlic_g": "Ajo (g)", "r_ginger_g": "Jengibre (g)", "r_fish_sauce_ml": "Salsa de pescado (ml)", "r_rice_flour_g": "Harina de arroz (g)", "r_sugar_g": "Azúcar (g)", "r_room_window_days": "Ventana ambiente (días)", "r_banchan_total_g": "Banchan en la mesa (g)", "r_rice_dry_g": "Arroz crudo (g)", "r_warnings": "Notas de seguridad alimentaria", "w_salt_low": "Sal por debajo del 2%: los márgenes de fermentación y seguridad se estrechan; las recetas suelen estar cerca del 2–3%.", "w_salt_high": "Sal por encima del 3,5%: fermentación lenta y kimchi muy salado; enjuaga bien.", "w_warm_room": "Ambiente cálido: acorta la ventana ambiente y refrigera antes.", "w_long_room": "Días planificados más allá de la ventana ambiente: pasa al refrigerador y madura en frío.", "w_food_safety": "Mantén el kimchi sumergido y los frascos limpios; descarta moho, viscosidad u olores extraños."}};
var FIELDS=[{"id": "cabbage_kg", "type": "number", "options": null, "default": 2}, {"id": "salt_pct", "type": "number", "options": null, "default": 2.5}, {"id": "ferment_days", "type": "number", "options": null, "default": 3}, {"id": "room_temp_c", "type": "number", "options": null, "default": 20}, {"id": "people", "type": "number", "options": null, "default": 4}, {"id": "banchan_count", "type": "number", "options": null, "default": 5}];
var lang=localStorage.getItem("ara1962-lang")||"en";
if(!I18N[lang])lang="en";
function t(k){return I18N[lang][k]||k;}
function buildForm(){
  var f=document.getElementById("form");f.innerHTML="";
  FIELDS.forEach(function(fd){
    var lab=document.createElement("label");lab.textContent=t("f_"+fd.id);
    var inp;
    if(fd.type==="select"){inp=document.createElement("select");
      fd.options.forEach(function(o){var op=document.createElement("option");op.value=o;op.textContent=t("opt_"+o);inp.appendChild(op);});
    }else{inp=document.createElement("input");inp.type="number";inp.step="any";}
    inp.id="in-"+fd.id;inp.value=fd.default;lab.appendChild(inp);f.appendChild(lab);
  });
}
function applyLang(){
  document.documentElement.lang=lang==="pt"?"pt-BR":lang;
  ["title","subtitle","hero","note","result","footer"].forEach(function(k){
    document.getElementById("t-"+k).textContent=t(k);});
  document.getElementById("run").textContent=t("run");
  document.getElementById("demo").textContent=t("demo");
  document.querySelectorAll(".langs button").forEach(function(b){
    b.classList.toggle("on",b.dataset.lang===lang);});
  var vals={};FIELDS.forEach(function(fd){var el=document.getElementById("in-"+fd.id);if(el)vals[fd.id]=el.value;});
  buildForm();
  FIELDS.forEach(function(fd){if(vals[fd.id]!==undefined)document.getElementById("in-"+fd.id).value=vals[fd.id];});
}
function fmt(v){
  if(Array.isArray(v))return v.map(function(x){return t("w_"+x)!==("w_"+x)?t("w_"+x):x;}).join(" ");
  if(v&&typeof v==="object")return Object.keys(v).map(function(k){return k.replace(/_/g," ")+": "+v[k];}).join(" · ");
  return String(v);
}
function render(data){
  var out=document.getElementById("out");out.innerHTML="";
  Object.keys(data).forEach(function(k){
    if(k==="warnings"&&(!data[k]||!data[k].length))return;
    var d=document.createElement("div");
    if(k==="warnings"){d.className="warn";d.textContent=t("r_warnings")+": "+fmt(data[k]);}
    else{d.className="stat";var b=document.createElement("b");b.textContent=fmt(data[k]);
      var s=document.createElement("span");s.textContent=t("r_"+k)!==("r_"+k)?t("r_"+k):k.replace(/_/g," ");
      d.appendChild(b);d.appendChild(s);}
    out.appendChild(d);
  });
}
function payload(){
  var p={};FIELDS.forEach(function(fd){var v=document.getElementById("in-"+fd.id).value;
    p[fd.id]=fd.type==="select"?v:Number(v);});return p;
}
document.getElementById("run").addEventListener("click",function(){
  fetch("/api/banchan",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(payload())})
    .then(function(r){return r.json();}).then(render);
});
document.getElementById("demo").addEventListener("click",function(){
  fetch("/api/demo").then(function(r){return r.json();}).then(render);
});
document.querySelectorAll(".langs button").forEach(function(b){
  b.addEventListener("click",function(){lang=b.dataset.lang;
    localStorage.setItem("ara1962-lang",lang);applyLang();});
});
applyLang();
fetch("/api/demo").then(function(r){return r.json();}).then(render);
</script></body></html>
"""
