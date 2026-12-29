"""Oferta y demanda (PPI).

Ejecutar:  python3 -m streamlit run oferta_demanda.py
"""
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Oferta y demanda",
    page_icon="🛒",
    layout="wide",
)

st.markdown(
    """
    <style>
      :root { color-scheme: light; }
      .stApp, header[data-testid="stHeader"], [data-testid="stAppViewContainer"] {
        background: #ede5c1 !important;
        color: #111111 !important;
      }
      .block-container {
        padding-top: 1rem !important;
        padding-bottom: 1.5rem !important;
        max-width: 100% !important;
      }
      iframe {
        background: #ede5c1 !important;
        border: none !important;
      }
    </style>
    """,
    unsafe_allow_html=True,
)

HTML = r'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Oferta y demanda</title>
<link href="https://fonts.googleapis.com/css2?family=Roboto+Mono:wght@400;500;700&display=swap" rel="stylesheet">
<style>
:root{color-scheme:light;--paper:#ede5c1;--grid:#8a846c;--green:#264e23;--leaf:#4b9143;--orange:#f4844d;--ink:#111;--white:#fff;--red:#d92d20;--blue:#1f3fd1}
*{box-sizing:border-box}[hidden]{display:none!important}
body{margin:0;font:16px/1.65 'Roboto Mono',ui-monospace,monospace;color:var(--ink);padding:24px 16px 48px;background-color:var(--paper);
background-image:linear-gradient(var(--grid) 2px,transparent 2px),linear-gradient(90deg,var(--grid) 2px,transparent 2px);background-size:96px 96px}
main{max-width:1040px;margin:auto;display:flex;flex-direction:column;gap:26px}
h1,h2,h3{color:var(--green);line-height:1.2;margin:0;text-wrap:balance}
h1{font-size:clamp(28px,5.5vw,54px);text-transform:uppercase}h2{font-size:clamp(22px,3.5vw,32px)}h3{font-size:19px}
header,.head{position:relative;background:var(--white);border:5px solid var(--ink);border-radius:26px;padding:30px}
header::before,.head::before{content:"";position:absolute;top:-14px;right:36px;width:200px;height:24px;
background:radial-gradient(circle 12px at 12px 12px,var(--leaf) 98%,transparent) 0 0/112px 24px,radial-gradient(circle 12px at 68px 12px,var(--orange) 98%,transparent) 0 0/112px 24px}
.head{padding:18px 26px}
.card{background:var(--white);border:3px solid var(--ink);border-radius:8px;padding:22px;min-width:0}.card>*+*{margin-top:14px}
nav{display:flex;flex-wrap:wrap;gap:10px}
button{font:700 15px 'Roboto Mono',monospace;border:3px solid var(--ink);border-radius:14px;background:var(--orange);color:var(--ink);padding:9px 16px;cursor:pointer}
nav button{background:var(--white);color:var(--green)}nav button[aria-selected=true]{background:var(--green);color:var(--white)}
:focus-visible{outline:4px solid var(--blue);outline-offset:2px}
section{display:flex;flex-direction:column;gap:22px}
.two{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,320px),1fr));gap:20px}.two>*{min-width:0}
.tag{display:inline-block;background:var(--orange);border-radius:10px;padding:2px 12px;font-weight:700;transform:rotate(-4deg)}
.num{list-style:none;padding:0;counter-reset:n}.num li{counter-increment:n;display:flex;gap:14px;align-items:flex-start;margin-bottom:12px}
.num li::before{content:counter(n);flex:0 0 36px;height:36px;border-radius:50%;border:2px solid var(--ink);background:var(--orange);display:grid;place-items:center}
.scroll{overflow-x:auto}table{width:100%;border-collapse:collapse}th,td{border:2px solid var(--ink);padding:7px 9px;text-align:left}th{background:var(--paper)}
input,select,textarea{font:500 15px 'Roboto Mono',monospace;border:2px solid var(--ink);border-radius:8px;padding:7px;background:var(--white);color:var(--ink);max-width:100%}
input.n{width:96px}textarea{width:100%;min-height:90px}input[type=range]{width:100%;accent-color:var(--green);padding:0;border:0}
.ok{background:#dcefd8!important;border-color:var(--leaf)!important}.no{background:#ffe3d6!important;border-style:dashed!important}
.box{background:var(--paper);border:2px solid var(--ink);border-radius:8px;padding:14px;overflow-wrap:anywhere}.msg{font-weight:700;min-height:1.6em}
svg{display:block;width:100%;height:auto;background:var(--white);border:3px solid var(--ink);border-radius:8px}
.red h3{color:var(--red)}.blue h3{color:var(--blue)}
</style>
</head>
<body>
<main>
<header><span class="tag">PPI · Matemáticas</span>
<h1>Oferta y demanda</h1>
<p>Relaciona el comportamiento de oferta y demanda en contextos de comercio a partir de funciones lineales y la aplicación de sistemas de ecuaciones, para discernir sobre las necesidades personales frente al consumo actual.</p></header>
<nav role="tablist" aria-label="Momentos del PPI">
<button role="tab" aria-selected="true" data-t="s1">1. Contexto</button>
<button role="tab" aria-selected="false" data-t="s2">2. Experiencia</button>
<button role="tab" aria-selected="false" data-t="s3">3. Reflexión</button>
<button role="tab" aria-selected="false" data-t="s4">4. Acción</button>
</nav>

<section id="s1">
<div class="head"><h2>Contexto: el termo de moda</h2></div>
<div class="card">
<p>Un termo se volvió tendencia en redes sociales y muchos estudiantes quieren comprarlo, aunque ya tienen uno. Las tiendas del barrio deciden cuántos vender según el precio. (Caso y datos ficticios.)</p>
<ul class="num">
<li><span><strong>Demanda:</strong> cuántas unidades quieren comprar las personas a cada precio. Si el precio sube, suelen comprar menos.</span></li>
<li><span><strong>Oferta:</strong> cuántas unidades quieren vender las tiendas a cada precio. Si el precio sube, suelen ofrecer más.</span></li>
</ul>
<p><strong>¿A qué precio coinciden compradores y vendedores? ¿Lo compramos porque lo necesitamos o porque está de moda?</strong></p>
</div>
</section>

<section id="s2" hidden>
<div class="head"><h2>Experiencia: el mercado del curso</h2></div>
<div class="card"><p>Muevan el precio y observen. Trabajen en equipos: un comprador, un vendedor, quien registra y quien modera.</p>
<label for="p">Precio del termo: <strong id="pv"></strong></label><input type="range" id="p" min="30" max="70" step="5" value="35">
<div class="two"><div class="box">Quieren comprar<br><strong id="qd"></strong></div><div class="box">Quieren vender<br><strong id="qs"></strong></div></div>
<p class="msg" id="state" aria-live="polite"></p></div>
<div class="card"><h3>Registren sus datos</h3>
<div class="scroll"><table><thead><tr><th>Precio (miles)</th><th>Demanda</th><th>Oferta</th><th>¿Qué ocurre?</th></tr></thead><tbody id="tb"></tbody></table></div>
<button id="chk">Revisar tabla</button><div class="msg" id="tmsg" aria-live="polite"></div></div>
<div class="card"><h3>¿Necesidad o deseo?</h3>
<p>Elijan con honestidad y comparen con otro equipo. No hay una única respuesta: expliquen en qué situación cambiaría.</p>
<div class="scroll"><table><tbody id="nd"></tbody></table></div>
<label>¿En qué no estuvieron de acuerdo y por qué?<textarea></textarea></label></div>
</section>

<section id="s3" hidden>
<div class="head"><h2>Reflexión: lo que dicen las rectas</h2></div>
<div class="card"><h3>Preguntas orientadoras</h3>
<ul class="num"><li><span>¿Qué pasa con la demanda cuando sube el precio? ¿Y con la oferta?</span></li><li><span>¿Hubo un precio en el que ambas coincidieron?</span></li><li><span>¿Quién influye en que algo parezca necesario?</span></li><li><span>Antes de comprar, ¿qué preguntas te harías?</span></li></ul></div>
<div class="card"><h3>Explicación formal</h3>
<p>Una función lineal tiene la forma <strong>y = mx + b</strong>. Aquí x es la cantidad de termos, y es el precio en miles de pesos, m es la pendiente (cuánto cambia el precio por cada unidad) y b es el corte con el eje Y.</p>
<p class="box">Demanda: y = −0,25x + 80<br>Oferta: y = 0,25x + 20</p>
<p>Las dos juntas forman un <strong>sistema de ecuaciones lineales 2×2</strong>. Su solución es el punto de equilibrio. Resolvamos por igualación:</p>
<div class="box" id="steps" aria-live="polite">Predigan la solución y avancen paso a paso.</div><button id="next">Ver el siguiente paso</button></div>
<div class="card"><h3>Cuando cambia la moda</h3>
<p>Si el termo se vuelve viral, la demanda pasa a ser y = −0,25x + 100 y la oferta no cambia. El nuevo equilibrio es de <strong>160 termos a $60.000</strong>. Se compran más unidades y cada una cuesta más.</p>
<p><strong>Discernir</strong> es preguntarse: ¿ya tengo algo que cumple esa función?, ¿puedo esperar?, ¿a qué dejo de destinar ese dinero?, ¿qué efecto tiene en el ambiente?</p></div>
</section>

<section id="s4" hidden>
<div class="head"><h2>Acción: encuentren el punto de intersección</h2></div>
<div class="card"><p>Despejen y en sus dos ecuaciones. Escriban la pendiente (m) y el corte con el eje Y (b). La gráfica y la solución se actualizan solas.</p>
<div class="two"><div>
<div class="red"><h3>Expresión 1</h3><p><label>Pendiente (m) = <input class="n" id="m1" inputmode="text" value="0,6"></label><br><label>Corte con eje Y (b) = <input class="n" id="b1" inputmode="text" value="20"></label></p><p id="e1"></p></div>
<div class="blue"><h3>Expresión 2</h3><p><label>Pendiente (m) = <input class="n" id="m2" inputmode="text" value="-0,3"></label><br><label>Corte con eje Y (b) = <input class="n" id="b2" inputmode="text" value="80"></label></p><p id="e2"></p></div>
<button id="reset">Reiniciar recurso</button></div>
<div><svg id="g" viewBox="0 0 500 500" role="img"></svg></div></div>
<div class="box" id="sol" aria-live="polite"></div>
<label><input type="checkbox" id="evq"> ¿Quieres evaluar un punto en particular?</label>
<div id="ev" hidden><label>x = <input class="n" id="px" inputmode="text"></label> <label>y = <input class="n" id="py" inputmode="text"></label><p class="msg" id="evr" aria-live="polite"></p></div></div>
<div class="card"><h3>Practiquen</h3><p>Resuelvan en el cuaderno y comprueben aquí.</p><button id="new">Nuevo sistema</button>
<form id="ex" hidden><p class="box" id="q"></p><label>x = <input class="n" id="ax" type="number" step="any" required></label> <label>y = <input class="n" id="ay" type="number" step="any" required></label> <button>Comprobar</button></form><div class="msg" id="emsg" aria-live="polite"></div></div>
<div class="card"><h3>Mi decisión de consumo</h3>
<p>Elijan un producto que quieran comprar. Averigüen precios y cuántas personas lo comprarían, planteen una recta de demanda y otra de oferta, y ubíquenlas en el graficador.</p>
<label>Producto, ecuaciones y punto de equilibrio<textarea></textarea></label>
<label>¿Lo necesito o lo deseo? Mi decisión y mis razones<textarea></textarea></label>
<p>Lo escrito aquí no se guarda al cerrar la página. Cópienlo en su cuaderno.</p></div>
<div class="card"><h3>Criterios de evaluación</h3><ul><li>Representa oferta y demanda con funciones lineales.</li><li>Resuelve el sistema e interpreta el punto de equilibrio.</li><li>Sustenta una decisión de consumo diferenciando necesidad y deseo.</li><li>Escucha y considera los argumentos de su equipo.</li></ul></div>
</section>
</main>
<script>
const $=i=>document.getElementById(i);
const num=v=>{const t=String(v).trim().replace('−','-').replace(',','.');return t===''?NaN:Number(t)};
const f=v=>(Math.round(v*100)/100).toLocaleString('es-CO').replace('-','−');
const tabs=document.querySelectorAll('[data-t]');
tabs.forEach(b=>b.onclick=()=>tabs.forEach(o=>{o.setAttribute('aria-selected',o===b);$(o.dataset.t).hidden=o!==b}));

const dem=p=>320-4*p, ofe=p=>4*p-80, what=p=>dem(p)>ofe(p)?'Escasez':dem(p)<ofe(p)?'Excedente':'Equilibrio';
function market(){const p=+$('p').value;$('pv').textContent='$'+p+'.000';$('qd').textContent=dem(p)+' termos';$('qs').textContent=ofe(p)+' termos';
$('state').textContent=what(p)==='Escasez'?'Escasez: faltan termos para quienes quieren comprar.':what(p)==='Excedente'?'Excedente: sobran termos en las tiendas.':'Equilibrio: las dos cantidades coinciden.'}
$('p').oninput=market;market();

const P=[30,40,50,60,70];
$('tb').innerHTML=P.map(p=>`<tr><td>${p}</td><td><input class="n" inputmode="numeric" aria-label="Demanda a ${p}"></td><td><input class="n" inputmode="numeric" aria-label="Oferta a ${p}"></td><td><select aria-label="Qué ocurre a ${p}"><option></option><option>Escasez</option><option>Equilibrio</option><option>Excedente</option></select></td></tr>`).join('');
$('chk').onclick=()=>{let good=0;[...$('tb').rows].forEach((r,i)=>{const p=P[i],x=[dem(p),ofe(p),what(p)];r.querySelectorAll('input,select').forEach((el,j)=>{const ok=el.value!==''&&(j<2?num(el.value):el.value)===x[j];el.className=(j<2?'n ':'')+(ok?'ok':'no');el.setAttribute('aria-invalid',!ok);good+=ok})});
$('tmsg').textContent=good===15?'¡Todo correcto! Describan el patrón.':`${good} de 15 correctas. Revisen las casillas punteadas.`};
$('nd').innerHTML=['Un termo cuando el tuyo está roto','Un segundo termo por el color de moda','Útiles para estudiar','El último modelo de celular','Zapatos para ir al colegio'].map(t=>`<tr><td>${t}</td><td><select aria-label="${t}"><option>Elige</option><option>Necesidad</option><option>Deseo</option><option>Depende</option></select></td></tr>`).join('');

const st=['Igualamos las dos expresiones de y: −0,25x + 80 = 0,25x + 20','Agrupamos las x: 80 − 20 = 0,25x + 0,25x','Operamos: 60 = 0,5x','Despejamos: x = 120 termos','Reemplazamos: y = 0,25 · 120 + 20 = 50','Solución (120, 50): a $50.000 se compran y se venden 120 termos.'];let k=0;
$('next').onclick=()=>{if(!k)$('steps').textContent='';const e=document.createElement('p');e.textContent=st[k++];$('steps').append(e);if(k===st.length)$('next').hidden=true};

const eq=(m,b)=>`y = ${f(m)}x ${b<0?'−':'+'} ${f(Math.abs(b))}`;
function nice(r){const e=10**Math.floor(Math.log10(r/8)),n=r/8/e;return(n<=1?1:n<=2?2:n<=5?5:10)*e}
function draw(){const ids=['m1','b1','m2','b2'],v=ids.map(i=>num($(i).value));
ids.forEach((i,j)=>$(i).className='n'+(Number.isFinite(v[j])?'':' no'));
if(!v.every(n=>Number.isFinite(n)&&Math.abs(n)<=1e6)){$('sol').textContent='Escriban cuatro números (entre −1.000.000 y 1.000.000).';$('g').innerHTML='';$('e1').textContent=$('e2').textContent='';return}
const[m1,b1,m2,b2]=v,one=Math.abs(m1-m2)>1e-9,xi=one?(b2-b1)/(m1-m2):0,yi=m1*xi+b1;
$('e1').textContent=eq(m1,b1);$('e2').textContent=eq(m2,b2);
const far=Math.abs(xi)>1e7;
const xs=[0,far?0:xi*1.8,one?0:10],ys=[0,b1,b2,far?0:yi*1.3];
let x0=Math.min(...xs),x1=Math.max(...xs,10),y0=Math.min(...ys),y1=Math.max(...ys,10);
const px=(x1-x0)*.08,py=(y1-y0)*.1;x0-=px;x1+=px;y0-=py;y1+=py;
const X=x=>(x-x0)/(x1-x0)*500,Y=y=>500-(y-y0)/(y1-y0)*500;
let s='';const sx=nice(x1-x0),sy=nice(y1-y0);
for(let i=Math.ceil(x0/sx);i*sx<=x1;i++){const t=i*sx;s+=`<path d="M${X(t)} 0V500" stroke="${i?'#ccc':'#111'}"/>`;if(i)s+=`<text x="${X(t)}" y="${Math.min(494,Math.max(12,Y(0)+15))}" font-size="11" text-anchor="middle">${f(t)}</text>`}
for(let i=Math.ceil(y0/sy);i*sy<=y1;i++){const t=i*sy;s+=`<path d="M0 ${Y(t)}H500" stroke="${i?'#ccc':'#111'}"/>`;if(i)s+=`<text x="${Math.min(470,Math.max(30,X(0)-5))}" y="${Y(t)+4}" font-size="11" text-anchor="end">${f(t)}</text>`}
[[m1,b1,'#d92d20',''],[m2,b2,'#1f3fd1','10 6']].forEach(([m,b,c,d])=>s+=`<path d="M${X(x0)} ${Y(m*x0+b)}L${X(x1)} ${Y(m*x1+b)}" stroke="${c}" stroke-width="4" stroke-dasharray="${d}"/>`);
if(one&&!far)s+=`<circle cx="${X(xi)}" cy="${Y(yi)}" r="8" fill="#f4844d" stroke="#111" stroke-width="2"/><text x="${X(xi)}" y="${Y(yi)-15}" font-size="14" font-weight="700" text-anchor="middle" stroke="#fff" stroke-width="4" paint-order="stroke">(${f(xi)}; ${f(yi)})</text>`;
$('g').innerHTML=s;
$('sol').textContent=one?`Igualación: ${f(m1)}x + (${f(b1)}) = ${f(m2)}x + (${f(b2)}). Entonces x = ${f(xi)} e y = ${f(yi)}. Punto de intersección: (${f(xi)}; ${f(yi)}).`:Math.abs(b1-b2)<1e-9?'Las rectas son la misma: hay infinitas soluciones.':'Las rectas son paralelas: el sistema no tiene solución.';
$('g').setAttribute('aria-label','Gráfica de dos rectas. '+$('sol').textContent);
evalPoint()}
function evalPoint(){const x=num($('px').value),y=num($('py').value);if(!Number.isFinite(x)||!Number.isFinite(y)){$('evr').textContent='';return}
const ok=(m,b)=>Math.abs(m*x+b-y)<=0.01,c1=ok(num($('m1').value),num($('b1').value)),c2=ok(num($('m2').value),num($('b2').value));
$('evr').textContent=`Expresión 1: ${c1?'sí':'no'} cumple. Expresión 2: ${c2?'sí':'no'} cumple. ${c1&&c2?'El punto es solución del sistema.':'El punto no es solución del sistema.'}`}
['m1','b1','m2','b2'].forEach(i=>$(i).oninput=draw);$('px').oninput=$('py').oninput=evalPoint;
$('evq').onchange=()=>$('ev').hidden=!$('evq').checked;
$('reset').onclick=()=>{[['m1','0,6'],['b1','20'],['m2','-0,3'],['b2','80'],['px',''],['py','']].forEach(([i,v])=>$(i).value=v);$('evq').checked=false;$('ev').hidden=true;draw()};
draw();

const r=(a,b)=>a+Math.floor(Math.random()*(b-a+1));let sol=[];
$('new').onclick=()=>{const x=r(2,12),m1=r(1,4),m2=-r(1,4),b1=r(1,20),y=m1*x+b1;sol=[x,y];$('q').textContent=`${eq(m1,b1)}   y   ${eq(m2,y-m2*x)}`;$('ex').hidden=false;$('ax').value=$('ay').value='';$('ax').className=$('ay').className='n';$('emsg').textContent=''};
$('ex').onsubmit=e=>{e.preventDefault();const a=num($('ax').value)===sol[0],b=num($('ay').value)===sol[1];$('ax').className='n '+(a?'ok':'no');$('ay').className='n '+(b?'ok':'no');$('emsg').textContent=a&&b?'¡Correcto! Verifiquen el punto en ambas ecuaciones.':'Aún no. Igualen las dos expresiones y revisen los signos.'};
</script>
</body>
</html>
'''

# Uso consistente de components.html para evitar fallos de compatibilidad con st.iframe
# y mantener un alto cómodo con scroll si se cambia de pestaña en Streamlit Community Cloud.
components.html(HTML, height=1450, scrolling=True)
