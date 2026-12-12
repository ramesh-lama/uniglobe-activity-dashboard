"""Build one HTML page per module from ../ModuleN.md."""
import json
import re
import sys
from pathlib import Path

import markdown
from markdown.extensions.tables import TableExtension
from markdown.extensions.fenced_code import FencedCodeExtension
from markdown.extensions.sane_lists import SaneListExtension

HERE = Path(__file__).parent
SRC = HERE.parent
LINKS = json.loads((HERE / "links.json").read_text()) if (HERE / "links.json").exists() else {}

STEPS = [
    ("M1", "Agriculture understanding"),
    ("M2", "Descriptive statistics"),
    ("M3", "Diagnostic analytics"),
    ("M4", "Predictive analytics"),
    ("M5", "RAG"),
    ("M6", "Agentic AI"),
]

PIC1 = """<svg viewBox="0 0 600 360" role="img" aria-label="Cross-section of a Terai rice field showing rain, a tubewell and pump, a field channel, a bund, standing water, puddled soil, groundwater and a canal">
<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5f7f8f"/><stop offset="1" stop-color="#a9c2c4"/></linearGradient>
<linearGradient id="wat" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7fb3c4"/><stop offset="1" stop-color="#4f8aa0"/></linearGradient>
<linearGradient id="gw" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3f6f86"/><stop offset="1" stop-color="#2b5266"/></linearGradient>
</defs>
<rect width="600" height="190" fill="url(#sky)"/>
<g fill="#e9eef0"><ellipse cx="150" cy="48" rx="70" ry="22"/><ellipse cx="200" cy="40" rx="50" ry="24"/><ellipse cx="420" cy="55" rx="80" ry="22"/><ellipse cx="470" cy="45" rx="45" ry="20"/></g>
<g stroke="#e9eef0" stroke-width="2" stroke-linecap="round" opacity=".8">
<line x1="130" y1="78" x2="122" y2="98"/><line x1="160" y1="80" x2="152" y2="100"/><line x1="190" y1="76" x2="182" y2="96"/><line x1="220" y1="80" x2="212" y2="100"/>
<line x1="400" y1="85" x2="392" y2="105"/><line x1="440" y1="82" x2="432" y2="102"/><line x1="480" y1="84" x2="472" y2="104"/></g>
<text x="235" y="64" class="lb">Monsoon rain</text>
<path d="M0 170 Q300 160 600 172 V190 H0Z" fill="#7a9a5c"/>
<rect y="190" width="600" height="60" fill="#8a6a45"/>
<rect y="250" width="600" height="45" fill="#6e5236"/>
<rect y="295" width="600" height="65" fill="url(#gw)"/>
<path d="M0 295 Q150 288 300 296 T600 294" stroke="#9fc6d6" stroke-width="2" fill="none" stroke-dasharray="6 6"/>
<rect x="150" y="182" width="330" height="14" fill="url(#wat)"/>
<path d="M138 196 Q144 172 156 176 L156 196Z M474 196 L474 176 Q486 172 492 196Z" fill="#9b7a50"/>
<g stroke="#4f8a3a" stroke-width="2.4" stroke-linecap="round" fill="none">
""" + "".join(
    f'<path d="M{x} 188 Q{x-6} 160 {x-12} 146"/><path d="M{x} 188 Q{x+2} 156 {x+4} 140"/><path d="M{x} 188 Q{x+8} 162 {x+16} 150"/>'
    for x in range(176, 470, 26)
) + """</g>
<g><rect x="40" y="128" width="54" height="40" fill="#c9b38a"/><path d="M34 130 L67 108 L100 130Z" fill="#7b4a2e"/>
<rect x="60" y="150" width="16" height="18" fill="#3a2a1c"/>
<rect x="64" y="168" width="8" height="150" fill="#5a6066"/><rect x="62" y="310" width="12" height="16" fill="#3e4448"/>
<path d="M94 160 H118 V188 H150" stroke="#5a6066" stroke-width="7" fill="none"/>
<path d="M150 188 h8" stroke="#7fb3c4" stroke-width="5"/></g>
<path d="M500 184 Q540 196 600 184 V200 H500Z" fill="url(#wat)"/>
<path d="M496 184 L500 200" stroke="#6e5236" stroke-width="4"/>
<g class="lb">
<text x="18" y="84">Shallow tubewell</text><text x="18" y="100">and pump</text>
<text x="96" y="214">Field channel</text>
<text x="300" y="126">Standing water</text>
<text x="420" y="224">Bund</text>
<text x="230" y="226">Puddled soil</text>
<text x="230" y="276">Subsoil</text>
<text x="380" y="330">Groundwater</text>
<text x="520" y="222">Canal</text>
</g>
<path d="M352 132 L352 184" stroke="#fff" stroke-width="1.2"/><path d="M462 210 L480 192" stroke="#fff" stroke-width="1.2"/>
</svg>"""

PIC2 = """<svg viewBox="0 0 600 360" role="img" aria-label="Timeline of an irrigation decision: last rainfall, the farmer deciding to irrigate, and water reaching the field, with two different intervals marked and the delay factors reported in the paper">
<text x="40" y="34" class="lb">Two intervals the paper reports. Do not confuse them.</text>
<g stroke="#e6efe6" stroke-width="2" fill="none"><path d="M80 112 V100 H520 V112"/></g>
<path d="M300 152 V140 H520 V152" stroke="#f2b705" stroke-width="3" fill="none"/>
<text x="300" y="92" class="lb" text-anchor="middle">Interval since the last rainfall event</text>
<text x="410" y="132" class="lbh" text-anchor="middle">Delay after deciding to irrigate</text>
<line x1="40" y1="200" x2="560" y2="200" stroke="#e6efe6" stroke-width="2"/>
<g fill="#e9eef0"><ellipse cx="72" cy="168" rx="22" ry="11"/><ellipse cx="90" cy="162" rx="16" ry="12"/></g>
<g stroke="#9fc6d6" stroke-width="2" stroke-linecap="round"><line x1="70" y1="182" x2="67" y2="190"/><line x1="82" y1="182" x2="79" y2="190"/><line x1="94" y1="182" x2="91" y2="190"/></g>
<rect x="278" y="172" width="44" height="22" rx="3" fill="#8a6a45"/>
<path d="M286 172 l5 8 -4 6 5 8 M304 172 l-3 7 5 6 -3 9 M316 176 l-4 6 3 6" stroke="#3a2a1c" stroke-width="1.6" fill="none"/>
<rect x="500" y="170" width="18" height="26" fill="#5a6066"/><path d="M518 178 H534 V186" stroke="#5a6066" stroke-width="5" fill="none"/>
<path d="M534 188 q-5 8 0 10 q5 -2 0 -10Z" fill="#7fb3c4"/>
<g fill="#e6efe6"><circle cx="80" cy="200" r="6"/><circle cx="300" cy="200" r="6"/><circle cx="520" cy="200" r="6"/></g>
<g class="lb" text-anchor="middle"><text x="80" y="226">Last rainfall</text><text x="300" y="226">Farmer decides to irrigate</text><text x="520" y="226">Water reaches field</text></g>
<text x="300" y="246" class="lbs" text-anchor="middle">cues such as soil cracks, crop, weather, neighbours</text>
<text x="40" y="289" class="lb">Reported</text><text x="40" y="307" class="lb">delay factors</text>
<rect x="200" y="272" width="64" height="24" rx="12" fill="#2c6a3e"/><text x="232" y="289" class="lb" text-anchor="middle">queues</text><rect x="272" y="272" width="182" height="24" rx="12" fill="#2c6a3e"/><text x="363" y="289" class="lb" text-anchor="middle">pump and tubewell access</text><rect x="200" y="302" width="88" height="24" rx="12" fill="#2c6a3e"/><text x="244" y="319" class="lb" text-anchor="middle">electricity</text><rect x="296" y="302" width="100" height="24" rx="12" fill="#2c6a3e"/><text x="346" y="319" class="lb" text-anchor="middle">maintenance</text><rect x="404" y="302" width="124" height="24" rx="12" fill="#2c6a3e"/><text x="466" y="319" class="lb" text-anchor="middle">cash constraints</text>
<text x="40" y="352" class="lbs">Themes from Urfels et al. (2020), Rupandehi, Banke and Kailali. Verify each one in the paper.</text>
</svg>"""

PIC3 = """<svg viewBox="0 0 600 360" role="img" aria-label="Fishbone diagram with long irrigation waiting times at the head and six branches of possible contributing factors">
<line x1="30" y1="180" x2="440" y2="180" stroke="#e6efe6" stroke-width="4"/>
<path d="M440 140 H590 V220 H440 L420 180Z" fill="#f2b705"/>
<text x="452" y="174" class="lbd">Long irrigation</text><text x="452" y="196" class="lbd">waiting times</text>
<g stroke="#e6efe6" stroke-width="2.5">
<line x1="90" y1="60" x2="150" y2="180"/><line x1="230" y1="60" x2="290" y2="180"/><line x1="370" y1="60" x2="430" y2="180"/>
<line x1="90" y1="300" x2="150" y2="180"/><line x1="230" y1="300" x2="290" y2="180"/><line x1="370" y1="300" x2="430" y2="180"/>
</g>
<g class="lb" text-anchor="end">
<text x="40" y="46" class="lbh" text-anchor="start">Infrastructure</text>
<text x="40" y="328" class="lbh" text-anchor="start">Cost</text>
<text x="102" y="100">pumps</text>
<text x="117" y="130">tubewells</text>
<text x="99" y="266">rental, fuel</text>
<text x="114" y="236">maintenance</text>
<text x="180" y="46" class="lbh" text-anchor="start">Water availability</text>
<text x="180" y="328" class="lbh" text-anchor="start">Labour and distance</text>
<text x="242" y="100">rainfall</text>
<text x="257" y="130">groundwater</text>
<text x="239" y="266">labour</text>
<text x="254" y="236">distance</text>
<text x="320" y="46" class="lbh" text-anchor="start">Electricity</text>
<text x="320" y="328" class="lbh" text-anchor="start">Coordination</text>
<text x="382" y="100">supply</text>
<text x="397" y="130">interruptions</text>
<text x="379" y="266">queues</text>
<text x="394" y="236">irrigation turns</text>
</g>
<text x="440" y="250" class="lbs">Candidate factors,</text><text x="440" y="268" class="lbs">to be checked against evidence</text>
</svg>"""

PIC4 = """<svg viewBox="0 0 600 360" role="img" aria-label="Illustration of a forecast: observed values up to the prediction time, then a forecast line inside an uncertainty band that widens further ahead, with training and test periods marked below">
<text x="40" y="32" class="lb">Field water need over time</text>
<line x1="40" y1="250" x2="570" y2="250" stroke="#e6efe6" stroke-width="1.5"/>
<path d="M360 150 C400 140 440 120 480 128 S550 150 570 140 L570 238 C540 232 510 214 480 206 S400 182 360 160Z" fill="#f2b705" opacity=".25"/>
<path d="M360 150 C400 140 440 120 480 128 S550 150 570 140" stroke="#f2b705" stroke-width="1.2" fill="none" opacity=".7"/>
<path d="M40 190 C70 170 90 200 120 182 S170 140 200 160 S250 205 280 180 S330 140 360 155" stroke="#e6efe6" stroke-width="3" fill="none"/>
""" + "".join(f'<circle cx="{x}" cy="{y}" r="3.5" fill="#e6efe6"/>' for x, y in [(40,190),(80,180),(120,182),(160,150),(200,160),(240,192),(280,180),(320,150),(360,155)]) + """
<path d="M360 155 C400 168 440 168 480 166 S550 180 570 188" stroke="#f2b705" stroke-width="3" fill="none" stroke-dasharray="8 6"/>
<line x1="360" y1="60" x2="360" y2="268" stroke="#e6efe6" stroke-width="1.5" stroke-dasharray="3 4"/>
<g class="lb">
<text x="130" y="120">Observed</text>
<text x="368" y="76">Prediction time</text>
<text x="470" y="108" class="lbh">Forecast</text>
<text x="420" y="232">Uncertainty grows</text>
</g>
<rect x="40" y="288" width="240" height="20" rx="4" fill="#2c6a3e"/>
<rect x="284" y="288" width="76" height="20" rx="4" fill="#f2b705"/>
<g class="lb"><text x="50" y="303">Training data (earlier)</text><text x="292" y="303" class="lbd">Test</text></g>
<text x="40" y="336" class="lbs">Keep time order: test on later data. Illustration only, not real data</text>
</svg>"""

MODULES = {
    1: dict(
        title="Module 1: Agriculture understanding",
        kicker="Smart Irrigation for rice farming in Nepal's Terai",
        lead="Understand the rice-farming system well enough to explain the irrigation problem from an agricultural perspective, before any sensors, models or code.",
        question="How do rice farmers in the selected Terai locality decide when to irrigate, obtain irrigation water, and manage delays when monsoon rainfall is insufficient?",
        pic=PIC1,
        caption="From water source to rice field: the system students must map first.",
        search="A student guide for Module 1 of a Smart Irrigation course on rice farming in Nepal's Terai. It explains the agricultural system, guiding questions, investigation dimensions, required Markdown deliverables, references and a completion checklist. It opens with a labelled cross-section of a paddy field and its irrigation pathway. Also a syllabus, course module or learning brief.",
    ),
    2: dict(
        title="Module 2: Descriptive analytics",
        kicker="Student investigation: what does the evidence tell us about rice irrigation in Nepal's Terai?",
        lead="Your group is a student data team supporting a local agriculture and irrigation planning group. Investigate a published study from Rupandehi, Banke and Kailali, describe what its evidence shows, and preserve it as a reliable knowledge base.",
        qlabel="The planning group needs to know",
        question="What does the available evidence describe about rice irrigation in the study context, how do the reported conditions differ, and how reliable is that description?",
        pic=PIC2,
        caption="The irrigation timeline behind Task 6: what starts and ends each delay clock.",
        search="A student investigation guide for Module 2 of a Smart Irrigation course. Groups act as a data team for a planning group, working from one research paper on groundwater irrigation in three Terai districts through ten story-based tasks: case context, evidence inventory, data dictionary, quality audit, frequencies, typical delay, district comparison, change over time, a dashboard and a knowledge base. It opens with a timeline diagram of irrigation delays.",
    ),
    3: dict(
        title="Module 3: Diagnostic analytics",
        kicker="Smart Irrigation for rice farming in Nepal's Terai",
        lead="Investigate why irrigation access and waiting times differ, through comparative analysis, correlation and association, and root cause analysis, while keeping association apart from cause.",
        question="Why do irrigation access, waiting times, or other observed irrigation conditions differ among farmers or locations in the selected study area, and what evidence helps explain these differences?",
        pic=PIC3,
        caption="A fishbone organises candidate causes; it does not prove any of them.",
        search="A student guide for Module 3 of a Smart Irrigation course: diagnostic analytics through comparative and stratified analysis, correlation and association, and root cause analysis with Five Whys and fishbone diagrams. It covers the learning progression, advanced extensions, the diagnostic knowledge base, required deliverables and a completion checklist. It opens with a fishbone diagram. Also a syllabus or course module.",
    ),
    4: dict(
        title="Module 4: Predictive analytics",
        kicker="Smart Irrigation in Nepal's Terai",
        lead="Formulate prediction problems for irrigation requirements and water-stress conditions, choose regression, classification or time-series forecasting, and evaluate predictions on data the model has not seen.",
        question="How can available historical and current agricultural information be used to predict future irrigation requirements or identify the likelihood of water-stress conditions in the selected study area?",
        pic=PIC4,
        caption="A forecast is made at a fixed moment, with only the information known then.",
        search="A student guide for Module 4 of a Smart Irrigation course: predictive analytics through regression, classification and time-series forecasting for irrigation requirements and water stress. It covers prediction targets, features, baselines, train and test splits, evaluation, the predictive knowledge base, required deliverables and a completion checklist. It opens with an annotated forecast chart with an uncertainty band. Also a syllabus or course module.",
    ),
}

CSS = """
:root{color-scheme:light dark;--bg:light-dark(#ffffff,#0e1711);--ink:light-dark(#14211a,#e4ede5);--mut:light-dark(#4b5c52,#a7b8ac);
--band:light-dark(#1d4a2c,#11301c);--leaf:light-dark(#eef5e9,#18281d);--line:light-dark(#d5e0d3,#2a3d2f);--acc:#f2b705;--link:light-dark(#1d6b3a,#8fd3a2)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
html{scroll-padding-top:72px}
body{margin:0;background:var(--bg);color:var(--ink);font:16.5px/1.6 Figtree,system-ui,sans-serif;overflow-x:clip}
a{color:var(--link)}
.band{padding-block:clamp(28px,4vw,64px);padding-left:max(5vw,16px,env(safe-area-inset-left,0px));padding-right:max(5vw,16px,env(safe-area-inset-right,0px))}
.wrap{max-width:1240px;margin:0 auto}
header{background:var(--band);color:#f1f6ef}
header .wrap{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.15fr);gap:clamp(20px,4vw,56px);align-items:center}
@media(max-width:860px){header .wrap{grid-template-columns:minmax(0,1fr)}}
.kick{margin:0 0 10px;color:#c9dcc8;font-size:15px}
h1{font-size:clamp(32px,4.6vw,52px);line-height:1.05;margin:0 0 16px;font-weight:700}
.lead{font-size:18px;margin:0 0 20px;color:#e2ece0;max-width:60ch}
.q{border-left:4px solid var(--acc);padding:4px 0 4px 16px;margin:0;font-size:17px;max-width:60ch}
.q b{display:block;color:var(--acc);font-size:14px;font-weight:600}
figure{margin:0}
figure svg{width:100%;height:auto;display:block;border-radius:10px;background:#163d24}
figcaption{font-size:14px;color:#c9dcc8;margin-top:8px}
.lb{fill:#f1f6ef;font:600 14px Figtree,sans-serif}.lbd{fill:#14211a;font:700 15px Figtree,sans-serif}
.lbh{fill:#f2b705;font:700 15px Figtree,sans-serif}.lbs{fill:#c9dcc8;font:italic 13px Figtree,sans-serif}
ol.steps{list-style:none;display:flex;flex-wrap:wrap;gap:6px;padding:0;margin:28px 0 0}
ol.steps li{flex:1 1 140px;padding:10px 12px;border-radius:8px;background:rgba(255,255,255,.08);font-size:14px;line-height:1.3}
ol.steps li b{display:block;font-size:13px;color:#c9dcc8}
ol.steps li.on{background:var(--acc);color:#14211a}ol.steps li.on b{color:#14211a}
ol.steps a{color:inherit;text-decoration:none}ol.steps a:hover{text-decoration:underline}
nav.toc{background:var(--leaf);border-bottom:1px solid var(--line)}
@media(min-width:900px){nav.toc{position:sticky;top:0;z-index:5}}
nav.toc .scroll{display:flex;gap:4px;max-width:1240px;margin:0 auto;padding:6px max(5vw,16px);white-space:nowrap}
nav.toc a{flex:none;padding:10px 12px;border-radius:6px;text-decoration:none;color:var(--ink);font-size:15px;min-height:44px;display:inline-flex;align-items:center}
nav.toc a:hover,nav.toc a:focus-visible{background:var(--line)}
main .wrap{display:grid;grid-template-columns:minmax(0,1fr) 300px;gap:clamp(24px,4vw,56px);align-items:start}
@media(max-width:1000px){main .wrap{grid-template-columns:minmax(0,1fr)}}
article{max-width:76ch}
article h2{font-size:clamp(24px,3vw,32px);line-height:1.15;margin:56px 0 12px;padding-top:20px;border-top:2px solid var(--ink)}
article h2:first-child{margin-top:0}
article hr{display:none}
article h4{font-size:17px;margin:24px 0 6px;color:var(--link)}
article h3{font-size:20px;line-height:1.25;margin:32px 0 8px}
article p,article li{max-width:70ch}
article ul,article ol{padding-left:1.3em}
article li{margin:3px 0}
p.out{background:var(--leaf);border-left:4px solid var(--acc);padding:12px 16px;border-radius:0 8px 8px 0}
p.lbl{margin:16px 0 4px;font-weight:700;color:var(--mut);font-size:15px}
blockquote{margin:16px 0;padding:12px 16px;border:1px dashed var(--line);border-radius:8px;color:var(--mut)}
blockquote p{margin:0}
.scroll{overflow-x:auto}
table{border-collapse:collapse;width:100%;margin:12px 0 20px;font-size:15px}
th,td{text-align:left;vertical-align:top;padding:9px 12px 9px 0;border-bottom:1px solid var(--line)}
th{border-bottom:2px solid var(--ink);font-weight:700}
td code{font-size:14px}
code{font-family:ui-monospace,Menlo,monospace;font-size:.92em;background:var(--leaf);padding:1px 5px;border-radius:4px;overflow-wrap:anywhere}
.pre{position:relative}
pre{overflow-x:auto;background:var(--leaf);padding:16px;border-radius:8px;font-size:14px;line-height:1.45}
pre code{background:none;padding:0}
button{font:inherit;cursor:pointer}
.copy{position:absolute;top:8px;right:8px;min-height:36px;padding:4px 12px;border-radius:6px;border:1px solid var(--line);background:var(--bg);color:var(--ink)}
ul.check{list-style:none;padding:0}
ul.check li{margin:0}
ul.check label{display:flex;gap:12px;align-items:flex-start;padding:8px 0;min-height:44px;cursor:pointer}
ul.check input{width:22px;height:22px;margin:2px 0 0;accent-color:#1d6b3a;flex:none}
aside{position:sticky;top:76px;display:grid;gap:16px}
@media(max-width:1000px){aside{position:static}}
.card{border:1px solid var(--line);border-radius:10px;padding:18px}
.card h4{margin:0 0 6px;font-size:16px}
.card p{margin:0;font-size:15px;color:var(--mut)}
.meter{height:10px;border-radius:5px;background:var(--line);overflow:hidden;margin:12px 0 6px}
.meter i{display:block;height:100%;background:var(--acc);width:0;transition:width .3s}
.big{font-size:36px;font-weight:700;line-height:1}
.gate{background:var(--band);color:#f1f6ef;border:0}.gate p{color:#dfe9dd}.gate h4{color:var(--acc)}.gate p+p{margin-top:8px}
footer{background:var(--band);color:#c9dcc8;font-size:14px}
footer .wrap{display:flex;flex-wrap:wrap;gap:12px 32px;justify-content:space-between}
footer a{color:#f1f6ef}
:focus-visible{outline:3px solid var(--acc);outline-offset:2px}
@media(prefers-reduced-motion:reduce){*{transition:none!important;scroll-behavior:auto!important}}
@media(max-width:600px){table{font-size:13px}.stack thead{display:none}.stack tr{display:grid;padding-block:10px;border-bottom:1px solid var(--line)}.stack td{display:flow-root;border:0;padding:3px 0;padding-inline-start:8em;text-align:start}.stack td::before{content:attr(data-l);float:inline-start;width:7.5em;margin-inline-start:-8em;white-space:normal;font-weight:700}.stack td:empty{display:none}}
"""

JS = """{
const key='uniglobe-module-'+document.body.dataset.m+'-checklist';
const boxes=[...document.querySelectorAll('ul.check input')];
let saved={};try{saved=JSON.parse(localStorage.getItem(key)||'{}')}catch(e){}
const meter=document.getElementById('meter'),count=document.getElementById('count');
const show=()=>{const n=boxes.filter(b=>b.checked).length;
 if(count)count.textContent=n+' of '+boxes.length;if(meter)meter.style.width=(boxes.length?100*n/boxes.length:0)+'%'};
boxes.forEach(b=>{b.checked=!!saved[b.id];b.addEventListener('change',()=>{saved[b.id]=b.checked;
 try{localStorage.setItem(key,JSON.stringify(saved))}catch(e){}show()})});
show();
document.getElementById('reset')?.addEventListener('click',()=>{boxes.forEach(b=>b.checked=false);saved={};
 try{localStorage.removeItem(key)}catch(e){}show()});
document.querySelectorAll('.copy').forEach(btn=>btn.addEventListener('click',async()=>{
 const t=btn.nextElementSibling.textContent;try{await navigator.clipboard.writeText(t);btn.textContent='Copied'}
 catch(e){btn.textContent='Copy failed'}setTimeout(()=>btn.textContent='Copy',1600)}));
}"""

STACK_JS = """new MutationObserver(()=>{for(const c of document.querySelectorAll('.stack td:not([data-l])')){let i=0,p=c;while(p=p.previousElementSibling)i+=p.colSpan;c.dataset.l=c.closest('table').rows[0].cells[i]?.textContent||''}}).observe(document,{childList:true,subtree:true})"""


def slugify(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def normalise(md, n):
    lines = md.rstrip().splitlines()
    while lines and lines[-1].strip() in ("-", ""):
        lines.pop()
    out = []
    for line in lines:
        if re.match(r"#\s+Module", line) or re.match(r"##\s+(Project:|Student Investigation)", line):
            continue  # hero carries the title
        if n == 2:  # Module 2 uses one level higher than the others
            if line.startswith("### "):
                line = "#" + line
            elif line.startswith("# "):
                line = "#" + line
            elif line.startswith("## ") and not re.match(r"##\s+\d+\.\s", line):
                line = "#" + line
        out.append(line)
    return "\n".join(out)


def section_label(text):
    text = re.sub(r"^\d+(\.\d+)*\.?\s*", "", text)
    text = text.split(":")[0].split(" — ")[0]
    short = {"Problem brief": "Problem", "Problem statement": "Problem"}
    return short.get(text, text)


def render(n):
    md = normalise((SRC / f"Module{n}.md").read_text(), n)
    html = markdown.markdown(md, extensions=[TableExtension(), FencedCodeExtension(), SaneListExtension()])

    toc = []

    def head(m):
        level, text = m.group(1), m.group(2)
        plain = re.sub(r"<[^>]+>", "", text)
        hid = slugify(plain)
        if level == "2":
            toc.append((hid, section_label(plain)))
        return f'<h{level} id="{hid}">{text}</h{level}>'

    html = re.sub(r"<h([23])>(.*?)</h\1>", head, html)
    # Expected output callouts and small labels
    html = re.sub(r"<p><strong>(Expected[^<]*|Important[^<]*|Remember:?|Gate to[^<]*|Final[^<]*|Why this matters:?|Create:?|Add to:?|Your investigation:?|Skills to discover:?)</strong>(?!</p>)",
                  r'<p class="out"><strong>\1</strong>', html)
    html = re.sub(r"<p><strong>([^<]{2,60})</strong></p>", r'<p class="lbl">\1</p>', html)
    # Checklists
    idx = [0]

    def box(m):
        idx[0] += 1
        return f'<li><label><input type="checkbox" id="c{idx[0]}"><span>{m.group(1)}</span></label></li>'

    html = re.sub(r"<li>\[ \]\s*(.*?)</li>", box, html, flags=re.S)
    html = re.sub(r"<ul>(\s*<li><label>)", r'<ul class="check">\1', html)
    # Tables: wide ones stack on phones
    def table(m):
        t = m.group(0)
        cols = t.split("</tr>")[0].count("<th")
        cls = ' class="stack"' if cols >= 3 else ""
        return f'<div class="scroll"><table{cls}>' + t[len("<table>"):] + "</div>"

    html = re.sub(r"<table>.*?</table>", table, html, flags=re.S)
    html = re.sub(r"<pre>", '<div class="pre"><button class="copy" type="button">Copy</button><pre>', html)
    html = html.replace("</pre>", "</pre></div>")
    # External links open outside the frame
    html = re.sub(r'<a href="(http[^"]+)">', r'<a href="\1" target="_blank" rel="noopener">', html)
    # Bare URLs inside list items become links
    html = re.sub(r"(<li>)(https?://[^\s<]+)(</li>)", r'\1<a href="\2" target="_blank" rel="noopener">\2</a>\3', html)
    return html, toc, idx[0]


def gate_text(n):
    md = (SRC / f"Module{n}.md").read_text()
    m = re.search(r"\*\*Gate to (Module \d)[^*]*\*\*\s*(.+)", md)
    if m:
        return m.group(1), "<p>" + re.sub(r"\*\*", "", m.group(2)).strip() + "</p>"
    m = re.search(r"(?m)^#+\s*Gate to (Module \d)[^\n]*\n(.*?)(?=^#|^---)", md, re.S)
    if m:
        return m.group(1), markdown.markdown(m.group(2).strip())
    return None


def page(n, local=False):
    def href(i):
        if local and i in MODULES:
            return f'href="Module{i}.html"'
        if not local and str(i) in LINKS:
            return f'href="{LINKS[str(i)]}" target="_blank" rel="noopener"'
        return None

    meta = MODULES[n]
    body, toc, nchecks = render(n)
    steps = []
    for i, (code, name) in enumerate(STEPS, 1):
        label = f"<b>{code}</b>{name}"
        if href(i) and i != n:
            label = f"<a {href(i)}>{label}</a>"
        attrs = ' class="on" aria-current="step"' if i == n else ""
        steps.append(f"<li{attrs}>{label}</li>")
    toc_html = "".join(f'<a href="#{h}">{t}</a>' for h, t in toc)
    gate = gate_text(n)
    gate_html = f'<div class="card gate"><h4>Gate to {gate[0]}</h4>{gate[1]}</div>' if gate else ""
    check_id = next((h for h, t in toc if "ompletion" in t), "")
    nav_mods = " · ".join(
        f"<a {href(i)}>Module {i}</a>" for i in MODULES if i != n and href(i)
    )
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{meta['title'].replace(':', '')}</title>
<meta name="claude:search" content="{meta['search']}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Figtree:ital,wght@0,400;0,600;0,700;1,400&display=swap" rel="stylesheet">
<style>{CSS}</style><script>{STACK_JS}</script></head>
<body data-m="{n}">
<header class="band"><div class="wrap">
<div><p class="kick">{meta['kicker']}</p><h1>{meta['title']}</h1><p class="lead">{meta['lead']}</p>
<p class="q"><b>{meta.get('qlabel', 'The problem to investigate')}</b>{meta['question']}</p></div>
<figure>{meta['pic']}<figcaption>{meta['caption']}</figcaption></figure>
</div><div class="wrap" style="display:block"><ol class="steps" aria-label="Course modules">{''.join(steps)}</ol></div></header>
<nav class="toc" aria-label="Sections"><div class="scroll">{toc_html}</div></nav>
<main class="band"><div class="wrap">
<article>{body}</article>
<aside>
<div class="card"><h4>Completion checklist</h4><p>Tick items as your group can explain them. Saved in this browser only.</p>
<div class="meter"><i id="meter"></i></div><div class="big" id="count">0 of {nchecks}</div>
<p style="margin-top:10px"><a href="#{check_id}">Go to the checklist</a> · <button id="reset" type="button" style="background:none;border:0;padding:0;color:var(--link);text-decoration:underline;min-height:0">Clear</button></p></div>
{gate_html}
</aside>
</div></main>
<footer class="band"><div class="wrap"><span>Smart Irrigation in Nepal's Terai · Module {n} of 6</span><span>{nav_mods}</span></div></footer>
<script>{JS}</script>
</body></html>"""


if __name__ == "__main__":
    out = SRC / "html"  # standalone copies for opening locally; modules link to sibling files
    out.mkdir(exist_ok=True)
    for n in MODULES:
        (HERE / f"module{n}.html").write_text(page(n))
        (out / f"Module{n}.html").write_text(page(n, local=True))
        print("wrote", f"site/module{n}.html", f"html/Module{n}.html")
