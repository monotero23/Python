"""Medir para habitar: actividad PPI de razones trigonométricas.

Ejecutar:  python medir_para_habitar.py
Crea el archivo medir_para_habitar.html junto a este script y lo abre en el navegador.
No requiere instalar librerías.
"""
import webbrowser
from pathlib import Path

HTML = r'''<!DOCTYPE html>
<html lang="es">
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Medir para habitar</title>
<meta name="claude:search" content="Actividad interactiva de trigonometría en español con el enfoque PPI. Los estudiantes miden rampas y alturas de su comunidad con razones trigonométricas y evalúan su accesibilidad. Diseño en grises de estilo arquitectónico con simuladores y ejercicios.">
<style>
/* Portada arquitectónica en grises y una pestaña por momento del PPI */
:root{color-scheme:light;--sky:#e6e6e6;--stone:#d3d3d3;--paper:#f5f5f5;--ink:#1f2020;--mid:#565858;--line:#8e8f8f;--mono:'Andale Mono','Andale Mono WT',AndaleMono,monospace}
*{box-sizing:border-box}[hidden]{display:none!important}
body{margin:0;background:linear-gradient(var(--sky),var(--stone)) fixed;color:var(--ink);font:16px/1.65 var(--mono);padding-inline:16px;padding-block:16px 48px}
main{max-width:1040px;margin:auto;display:flex;flex-direction:column;gap:16px}
h1,h2,h3{font-weight:400;line-height:1.15;margin:0;text-wrap:balance}
h1{font-size:clamp(36px,7vw,72px);letter-spacing:-2px}h2{font-size:30px}h3{font-size:21px}
header{position:relative;background:var(--sky)}header svg{display:block;width:100%;height:auto}
.title{padding:20px;display:flex;flex-direction:column;gap:12px}
.tag{align-self:flex-start;background:var(--ink);color:#fff;padding:8px 16px;font-size:13px}
nav{display:flex;flex-wrap:wrap;gap:8px}
button{font:15px var(--mono);border:2px solid var(--ink);border-radius:99px;background:var(--ink);color:#fff;padding:9px 18px;cursor:pointer}
nav button{background:transparent;color:var(--ink)}nav button[aria-selected=true]{background:var(--ink);color:#fff}
:focus-visible{outline:3px solid var(--ink);outline-offset:3px}
section{display:flex;flex-direction:column;gap:16px}
.card{background:var(--paper);border-top:6px solid var(--ink);padding:22px;min-width:0}.card>*+*{margin-top:14px}
.two{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,320px),1fr));gap:20px}.two>*{min-width:0}
.scroll{overflow-x:auto}table{width:100%;border-collapse:collapse}th,td{border:1px solid var(--line);padding:8px;text-align:left}th{background:var(--stone);font-weight:400}
input,select,textarea{font:15px var(--mono);border:1px solid var(--mid);background:#fff;color:var(--ink);padding:7px;max-width:100%}
input.n{width:110px}textarea{width:100%;min-height:90px}input[type=range]{width:100%;accent-color:var(--ink);border:0;padding:0;background:transparent}
.ok{border:3px solid var(--ink)!important}.no{border:3px dashed var(--mid)!important}
.big{font-size:20px}.box{background:var(--sky);padding:14px;overflow-wrap:anywhere}.note{font-size:13px;color:var(--mid)}.msg{min-height:1.6em;font-size:17px}
svg.fig{width:100%;height:auto;display:block;background:var(--sky)}
a{color:var(--ink)}
</style>
<main>
<header>
<svg viewBox="0 0 1040 250" aria-hidden="true">
<defs><pattern id="br" width="28" height="14" patternUnits="userSpaceOnUse"><rect width="28" height="14" fill="#c4c4c4"/><path d="M0 0H28M0 7H28M7 0V7M21 7V14" stroke="#7d7e7e" fill="none"/></pattern></defs>
<rect width="1040" height="250" fill="#e6e6e6"/>
<path d="M0 0H1040V150L640 200L690 45H90Z" fill="url(#br)"/>
<path d="M90 45H650V53H96Z" fill="#1f2020"/>
<path d="M140 250L440 140H640L800 250Z" fill="url(#br)"/>
<path d="M760 188L1040 140V250H880L760 215Z" fill="#f5f5f5"/>
<path d="M760 188L1040 140M760 188V215L880 250M800 181V227M850 173V241M915 162V250M990 149V250" stroke="#1f2020" stroke-width="5" fill="none"/>
<path d="M400 250L480 140M470 250L525 140" stroke="#1f2020" stroke-width="3"/>
</svg>
<div class="title">
<span class="tag">PPI · Matemáticas · Trigonometría</span>
<h1>Medir para habitar</h1>
<p style="margin:0;max-width:70ch">Resuelve situaciones de medición indirecta con razones trigonométricas, en el entorno construido de su comunidad, para leer de manera crítica las condiciones que ese entorno impone a quienes lo habitan.</p>
</div>
</header>
<nav role="tablist" aria-label="Momentos del PPI">
<button role="tab" aria-selected="true" data-t="s1">1. Contexto</button>
<button role="tab" aria-selected="false" data-t="s2">2. Experiencia</button>
<button role="tab" aria-selected="false" data-t="s3">3. Reflexión</button>
<button role="tab" aria-selected="false" data-t="s4">4. Acción</button>
</nav>

<section id="s1">
<div class="card"><h2>Contexto: una rampa que no todos pueden subir</h2>
<p>La biblioteca del barrio tiene la entrada a <strong>0,60 m</strong> sobre el andén. Para cumplir con el acceso, se construyó una rampa que avanza <strong>5 m</strong> en horizontal. Doña Rosa, que usa silla de ruedas, dice que no puede subirla sin ayuda. (Caso ficticio.)</p>
<p class="big">¿La rampa permite entrar con autonomía? ¿Cómo comprobarlo sin medir el ángulo directamente?</p>
<p>En ingeniería civil y arquitectura, muchas medidas se obtienen de forma <strong>indirecta</strong>: a partir de distancias o ángulos fáciles de medir se calculan los que no se pueden alcanzar.</p>
<h3>Referencia de pendientes máximas</h3>
<div class="scroll"><table><tr><th>Longitud del tramo</th><th>Pendiente máxima</th></tr><tr><td>Hasta 1,5 m</td><td>12 %</td></tr><tr><td>Más de 1,5 m y hasta 3 m</td><td>10 %</td></tr><tr><td>Más de 3 m y hasta 6 m</td><td>8 %</td></tr><tr><td>Más de 6 m y hasta 10 m</td><td>6 %</td></tr></table></div>
<p class="note">Fuente: <a href="https://www.bucaramanga.gov.co/wp-content/uploads/2024/02/CARTILLA%20LINEAMIENTOS%20DE%20DISE%C3%91O%20-%20ACCESIBILIDAD_2023.pdf" target="_blank" rel="noopener">cartilla de accesibilidad de Bucaramanga (2023)</a>. Para una obra real se debe consultar la NTC 4143 vigente. En esta actividad la longitud se toma en horizontal.</p></div>
</section>

<section id="s2" hidden>
<div class="card"><h2>Experiencia: armen los triángulos de la obra</h2>
<p>Materiales: 2 m de cuerda, cinta, metro y transportador. En equipos de cuatro (quien sostiene, quien mide, quien anota y quien verifica):</p>
<ol><li>Marquen en el piso una línea horizontal.</li><li>Tensen 1 m de cuerda desde un extremo formando 30°.</li><li>Desde la punta, bajen en ángulo recto hasta la línea. Midan los dos catetos.</li><li>Repitan con 45° y 60°.</li></ol>
<div class="scroll"><table><thead><tr><th>Ángulo</th><th>Cateto horizontal (m)</th><th>Cateto vertical (m)</th></tr></thead><tbody>
<tr><td>30°</td><td><input class="n" aria-label="Horizontal a 30 grados"></td><td><input class="n" aria-label="Vertical a 30 grados"></td></tr>
<tr><td>45°</td><td><input class="n" aria-label="Horizontal a 45 grados"></td><td><input class="n" aria-label="Vertical a 45 grados"></td></tr>
<tr><td>60°</td><td><input class="n" aria-label="Horizontal a 60 grados"></td><td><input class="n" aria-label="Vertical a 60 grados"></td></tr></tbody></table></div>
<label>¿Qué patrón observan? ¿Qué pasa entre 30° y 60°? Si la cuerda midiera 4 m, ¿cuánto medirían los catetos?<textarea></textarea></label></div>
<div class="card"><h3>Órdenes de trabajo: remodelación de la biblioteca</h3>
<p>El sensor de obra registra el giro acumulado desde la horizontal (positivo en contra de las manecillas del reloj). Por eso a veces muestra ángulos mayores que 360° o negativos. Hallen el ángulo entre 0° y 360° y los dos catetos, con dos decimales.</p>
<div class="two" id="orders"></div></div>
</section>
<section id="s3" hidden>
<div class="card"><h2>Reflexión: lo que dice el entorno</h2>
<h3>Preguntas orientadoras</h3>
<ul><li>¿Qué medidas pudieron tomar directamente y cuáles calcularon?</li><li>¿Para quién está pensada una rampa muy inclinada?</li><li>¿Quién queda por fuera y quién decide cómo se construye?</li><li>¿Basta con que exista una rampa para decir que un lugar es accesible?</li></ul></div>
<div class="card"><h3>Explicación formal</h3>
<div class="two"><svg class="fig" viewBox="0 0 420 230" role="img" aria-label="Triángulo rectángulo con ángulo theta, cateto opuesto, cateto adyacente e hipotenusa">
<path d="M40 190H370V40Z" fill="#d3d3d3" stroke="#1f2020" stroke-width="3"/><path d="M352 190V172H370" fill="none" stroke="#1f2020"/><path d="M90 190A50 50 0 0 0 85.5 169.3" fill="none" stroke="#1f2020" stroke-width="2"/>
<g fill="#1f2020" font-size="14"><text x="100" y="182">θ</text><text x="205" y="214" text-anchor="middle">cateto adyacente</text><text x="375" y="24" text-anchor="end">cateto opuesto ↓</text><text x="170" y="100" text-anchor="middle" transform="rotate(-24.4 170 100)">hipotenusa</text></g></svg>
<div class="box big">sen θ = opuesto / hipotenusa<br>cos θ = adyacente / hipotenusa<br>tan θ = opuesto / adyacente</div></div>
<p>En un triángulo rectángulo, estas razones dependen solo del ángulo. La pendiente de una rampa es tan θ escrita como porcentaje.</p>
<h3>Resolvamos el caso de la biblioteca</h3>
<div id="steps" class="box" aria-live="polite">Predigan el resultado y avancen paso a paso.</div><button id="next">Ver el siguiente paso</button></div>
<div class="card"><h3>Ángulos notables y coterminales</h3>
<div class="scroll"><table><tr><th>θ</th><th>sen θ</th><th>cos θ</th><th>tan θ</th></tr><tr><td>30°</td><td>1/2</td><td>√3/2</td><td>√3/3</td></tr><tr><td>45°</td><td>√2/2</td><td>√2/2</td><td>1</td></tr><tr><td>60°</td><td>√3/2</td><td>1/2</td><td>√3</td></tr></table></div>
<p class="box big">cateto vertical = hipotenusa × sen θ<br>cateto horizontal = hipotenusa × cos θ</p>
<p>Dos ángulos son <strong>coterminales</strong> si terminan en la misma posición: difieren en vueltas completas (θ + 360° × k, con k entero). Tienen las mismas razones trigonométricas. Por ejemplo, 390° y −330° son coterminales con 30°.</p></div>
<div class="card"><h3>Medir alturas sin subirse</h3>
<p>Con un clinómetro se mide el ángulo de elevación hasta el borde superior de un edificio. Luego:</p>
<p class="box big">altura = altura de los ojos + distancia × tan θ</p>
<p>Ejemplo: con los ojos a 1,50 m, a 12 m del muro y con θ = 35°: 1,50 + 12 × 0,700 ≈ <strong>9,90 m</strong>.</p></div>
</section>

<section id="s4" hidden>
<div class="card"><h2>Acción: practiquen</h2>
<p>Respondan con dos decimales. Calculadora en modo grados.</p>
<nav aria-label="Tipo de ejercicio"><button data-e="alt">Altura de un edificio</button><button data-e="lar">Longitud de una rampa</button><button data-e="ang">Ángulo de una escalera</button></nav>
<form id="ex"><p id="q">Elijan un tipo de ejercicio.</p><div id="ans" hidden><label>Respuesta <input class="n" id="a" type="number" step="any" required></label> <span id="u"></span> <button>Comprobar</button></div></form>
<div class="msg" id="emsg" aria-live="polite"></div></div>
<div class="card"><h2>Lean su colegio</h2>
<p>Elijan una columna, un muro, un poste o un árbol. Construyan un clinómetro con un transportador, un hilo y un peso.</p>
<ol><li>Aléjense hasta ver la parte más alta con un ángulo de 30°, 45° o 60°.</li><li>Midan la distancia horizontal hasta la base (cateto adyacente).</li><li>Midan la altura de los ojos de quien observa.</li><li>Repitan con otro ángulo notable y comparen los resultados.</li></ol>
<p><label>Objeto <input id="pl" type="text"></label></p>
<p><label>Ángulo <select id="mt"><option>30</option><option selected>45</option><option>60</option></select>°</label></p>
<p><label>Distancia (m) <input class="n" id="md" type="number" step="0.01" min="0"></label> <label>Altura de los ojos (m) <input class="n" id="mh" type="number" step="0.01" min="0"></label></p>
<label>Antes de revisar: ¿qué altura calculó el equipo? (m) <input class="n" id="mc" type="number" step="0.01"></label> <button id="mb">Comparar</button>
<p class="box" id="mres" aria-live="polite">Completen las medidas y su cálculo.</p>
<label>Lectura crítica: ¿ese elemento ayuda o estorba a quienes usan el colegio (paso, visibilidad, sombra, seguridad)? En el colegio no hay rampas: ¿a quién afecta y qué propondrían?<textarea></textarea></label>
<p class="note">Lo escrito aquí no se guarda al cerrar la página. Cópienlo en su cuaderno.</p></div>
<div class="card"><h3>Criterios de evaluación</h3><ul><li>Representa la situación con un triángulo rectángulo y elige la razón adecuada.</li><li>Calcula y verifica si el resultado es razonable.</li><li>Sustenta un juicio sobre el espacio a partir de sus medidas y de la experiencia de quienes lo usan.</li><li>Escucha al equipo y propone una mejora viable.</li></ul></div>
</section>
</main>
<script>
const $=i=>document.getElementById(i),f=(v,n=2)=>v.toFixed(n).replace('.',',');
const tabs=document.querySelectorAll('[data-t]');
tabs.forEach(b=>b.onclick=()=>tabs.forEach(o=>{o.setAttribute('aria-selected',o===b);$(o.dataset.t).hidden=o!==b}));
const O=[['Escalera de mantenimiento',4,420,60,'La escalera se apoya en el muro. ¿A qué distancia queda la base y qué altura alcanza?'],
['Tensor del toldo de entrada',6,-315,45,'El tensor va del piso a la fachada. ¿Dónde se ancla y a qué altura llega?'],
['Viga de la cubierta',5,390,30,'¿Cuánto espacio cubre en horizontal y cuánto sube?'],
['Brazo de la grúa',10,-300,60,'¿Qué alcance horizontal tiene y qué altura gana?']];
$('orders').innerHTML=O.map(([t,l,g,,q],i)=>`<form class="box" data-i="${i}"><h3>${i+1}. ${t}</h3><p>Longitud: <strong>${l} m</strong><br>Lectura del sensor: <strong>${g}°</strong></p><p>${q}</p><p><label>Ángulo equivalente (°) <input class="n" inputmode="decimal"></label><br><label>Cateto horizontal (m) <input class="n" inputmode="decimal"></label><br><label>Cateto vertical (m) <input class="n" inputmode="decimal"></label></p><button>Revisar</button><div class="msg" aria-live="polite"></div></form>`).join('');
$('orders').querySelectorAll('form').forEach(F=>F.onsubmit=e=>{e.preventDefault();const[,l,,a]=O[F.dataset.i],x=[a,l*Math.cos(a*Math.PI/180),l*Math.sin(a*Math.PI/180)];let all=true;
F.querySelectorAll('input').forEach((el,j)=>{const ok=Math.abs(parseFloat(el.value.replace(',','.'))-x[j])<=(j?0.02:0);el.className='n '+(ok?'ok':'no');all=all&&ok});
F.querySelector('.msg').textContent=all?'¡Correcto! Dibujen el triángulo y ubiquen cada cateto.':'Revisen las casillas punteadas. Sumen o resten 360° y piensen qué lado queda junto al ángulo.'});

const st=['Modelo: desnivel 0,60 m (cateto opuesto) y avance 5 m (cateto adyacente).','tan θ = 0,60 / 5 = 0,12, es decir, una pendiente del 12 %.','θ = arctan(0,12) ≈ 6,84°. Un ángulo pequeño puede ser una barrera grande.','Para un tramo de 5 m el máximo es 8 %: la rampa no cumple.','Propuesta: dos tramos que suban 0,30 m cada uno al 8 %. Cada uno avanza 0,30 / 0,08 = 3,75 m, con un descanso entre ellos.'];let k=0;
$('next').onclick=()=>{if(!k)$('steps').textContent='';const e=document.createElement('p');e.textContent=st[k++];$('steps').append(e);if(k===st.length)$('next').hidden=true};

const r=(a,b)=>a+Math.floor(Math.random()*(b-a+1));let sol=0;
const G={alt(){const d=r(8,30),t=r(25,60);sol=1.5+d*Math.tan(t*Math.PI/180);return[`A ${d} m de un edificio, con los ojos a 1,50 m del suelo, el ángulo de elevación hasta la cubierta es ${t}°. ¿Qué altura tiene el edificio?`,'m']},
lar(){const h=r(3,9)/10,t=r(3,7);sol=h/Math.sin(t*Math.PI/180);return[`Una rampa debe subir ${f(h)} m con una inclinación de ${t}°. ¿Cuál es su longitud inclinada?`,'m']},
ang(){const h=r(15,19),p=r(26,32);sol=Math.atan(h/p)*180/Math.PI;return[`Cada escalón de una escalera mide ${h} cm de alto y ${p} cm de huella. ¿Qué ángulo de inclinación tiene la escalera?`,'grados']}};
document.querySelectorAll('[data-e]').forEach(b=>b.onclick=()=>{const[q,u]=G[b.dataset.e]();$('q').textContent=q;$('u').textContent=u;$('a').value='';$('a').className='n';$('emsg').textContent='';$('ans').hidden=false});
$('ex').onsubmit=e=>{e.preventDefault();const ok=Math.abs(+$('a').value-sol)<=0.05;$('a').className='n '+(ok?'ok':'no');$('emsg').textContent=ok?'¡Correcto! Dibujen el triángulo y expliquen la razón que usaron.':'Aún no. Revisen qué lados conocen y el modo de la calculadora.'};
$('mb').onclick=()=>{const t=+$('mt').value,d=+$('md').value,o=+$('mh').value,c=+$('mc').value;
if(!(d>0&&o>0&&c>0)){$('mres').textContent='Completen la distancia, la altura de los ojos y su cálculo.';return}
const h=o+d*Math.tan(t*Math.PI/180);$('mres').textContent=(Math.abs(c-h)<=0.05?'¡Coincide! ':'Revisen: ')+'altura = '+f(o)+' + '+f(d)+' × tan '+t+'° = '+f(h)+' m.'};
</script>
'''


def main():
    destino = Path(__file__).resolve().with_name("medir_para_habitar.html")
    destino.write_text(HTML, encoding="utf-8")
    print(f"Actividad creada en: {destino}")
    if not webbrowser.open(destino.as_uri()):
        print("Abre ese archivo con tu navegador.")


if __name__ == "__main__":
    main()
