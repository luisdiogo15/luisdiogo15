"""Gerador histórico dos banners da primeira versão.

Os SVGs aprovados atualmente são editados diretamente em assets/.
Este script só deve ser executado para regenerar deliberadamente a versão antiga:
    python3 scripts/generate-project-art.py --legacy
"""
import sys

if "--legacy" not in sys.argv:
    raise SystemExit("Os banners atuais são os SVGs editáveis em assets/. Use --legacy apenas para restaurar a versão antiga.")

from pathlib import Path
from html import escape

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
ASSETS.mkdir(exist_ok=True)


def text(x, y, value, size=20, fill="#f2eef9", weight=500, anchor="start", mono=False):
    family = "ui-monospace, SFMono-Regular, Consolas, monospace" if mono else "system-ui, -apple-system, Segoe UI, sans-serif"
    return f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{escape(value)}</text>'


def rect(x, y, w, h, fill, stroke="none", radius=8):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" fill="{fill}" stroke="{stroke}"/>'


def line(x1, y1, x2, y2, stroke, width=2, extra=""):
    return f'<path d="M{x1} {y1}L{x2} {y2}" fill="none" stroke="{stroke}" stroke-width="{width}" stroke-linecap="round" {extra}/>'


def dot(x, y, r, fill, extra=""):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" {extra}/>'


def banner(file, title, subtitle, note, accent, bg, scene, css, desc, title_size=42):
    # Wide editorial illustration: the textual side stays stable while the technical story moves.
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="236" viewBox="0 0 1200 236" role="img" aria-labelledby="title desc">
<title id="title">{escape(title)}</title><desc id="desc">{escape(desc)}</desc>
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#16151c"/><stop offset="1" stop-color="{bg}"/></linearGradient>
  <radialGradient id="glow"><stop stop-color="{accent}" stop-opacity=".16"/><stop offset="1" stop-color="{accent}" stop-opacity="0"/></radialGradient>
  <pattern id="grid" width="25" height="25" patternUnits="userSpaceOnUse"><path d="M25 0H0V25" fill="none" stroke="{accent}" stroke-opacity=".07"/></pattern>
  <clipPath id="frame"><rect x="1" y="1" width="1198" height="234" rx="17"/></clipPath>
</defs>
<style>
{css}
@media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; }} }}
</style>
<g clip-path="url(#frame)">
  <rect width="1200" height="236" fill="url(#bg)"/><ellipse cx="955" cy="110" rx="340" ry="215" fill="url(#glow)"/>
  <rect x="612" width="588" height="236" fill="url(#grid)"/>
  <path d="M610 28V208" stroke="{accent}" stroke-opacity=".24"/>
  <rect x="43" y="34" width="43" height="4" rx="2" fill="{accent}"/>
  {text(42,94,title,title_size,weight=760)}
  {text(43,142,subtitle,25,"#e3dfeb",weight=550)}
  {text(43,190,note,19,accent,weight=600)}
  {scene}
</g><rect x="1" y="1" width="1198" height="234" rx="17" fill="none" stroke="{accent}" stroke-opacity=".37" stroke-width="2"/>
</svg>'''
    (ASSETS / file).write_text(svg, encoding="utf-8")


# FitTrack: animated dumbbell repetitions and a set-completion log, rather than a dashboard.
purple = "#c3a9ff"
sets = ""
for i in range(3):
    y = 52 + i * 48
    sets += rect(908, y, 237, 36, "#2e2441", "#715a98", 7) + text(922, y + 24, f"Série {i+1}", 17, "#e9defd", 600)
    sets += f'<g class="set s{i+1}">{dot(1120,y+18,10,purple)}<path d="M1115 {y+18}l3 3 6-7" fill="none" stroke="#241a35" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/></g>'
fit = f'''<circle cx="760" cy="118" r="78" fill="#241d34" stroke="#785ba8"/>
<circle cx="760" cy="118" r="66" fill="none" stroke="#d5bdff" stroke-opacity=".20" stroke-width="4"/>
<circle class="timer" cx="760" cy="118" r="66" fill="none" stroke="{purple}" stroke-width="4" pathLength="1" stroke-dasharray=".74 .26" stroke-linecap="round" transform="rotate(-90 760 118)"/>
<g class="lift" fill="{purple}"><rect x="711" y="111" width="98" height="14" rx="6"/><rect x="702" y="98" width="13" height="40" rx="4"/><rect x="716" y="88" width="16" height="60" rx="5"/><rect x="788" y="88" width="16" height="60" rx="5"/><rect x="805" y="98" width="13" height="40" rx="4"/></g>
{line(850,118,893,118,"#a58cdd",2,'stroke-dasharray="5 5"')}{sets}'''
banner("fittrack.svg", "FitTrack", "Cada série conta.", "Treino · Registo · Descanso", purple, "#302343", fit, '''
.lift { animation:rep 1.8s ease-in-out infinite; }
.timer { animation:timer 5.4s linear infinite; }
.set { opacity:1; animation:complete 5.4s ease-in-out infinite backwards; }
.s2 { animation-delay:1.8s; } .s3 { animation-delay:3.6s; }
@keyframes rep { 0%,100% { transform:translateY(7px); } 50% { transform:translateY(-13px); } }
@keyframes timer { to { stroke-dashoffset:-1; } }
@keyframes complete { 0%,19% { opacity:.28; } 32%,91% { opacity:1; } 100% { opacity:.28; } }
''', "Ilustração de halteres em movimento, temporizador e três séries registadas; exemplo fictício.")

# Madeira: a route drawn across abstract terrain, with successive destinations.
green = "#8de0bc"
route = "M650 169 C700 90 744 179 797 124 S883 48 922 108 S1002 171 1052 83 1117 59 1150 59"
madeira = f'''<g fill="none" stroke="#75c7a6" stroke-opacity=".25" stroke-width="1.7"><path d="M630 198Q695 149 742 177T834 112T922 153T1017 99T1175 183"/><path d="M630 213Q695 167 742 193T834 135T922 181T1017 127T1175 206"/><path d="M641 107Q715 26 777 104T891 57T1000 91T1154 26"/></g>
<path d="{route}" fill="none" stroke="#52a585" stroke-opacity=".26" stroke-width="5" stroke-linecap="round"/>
<path class="route" d="{route}" pathLength="1" fill="none" stroke="{green}" stroke-width="4" stroke-linecap="round" stroke-dasharray="1"/>
<g stroke="#e2fff0" stroke-width="2"><circle class="place p1" cx="650" cy="169" r="7" fill="#4d9c80"/><circle class="place p2" cx="797" cy="124" r="7" fill="#4d9c80"/><circle class="place p3" cx="1052" cy="83" r="7" fill="#4d9c80"/><circle class="place p4" cx="1150" cy="59" r="9" fill="#f3d991"/></g>
{text(651,197,"Funchal",16,"#bfead5",anchor="start")}{text(797,101,"Encumeada",16,"#bfead5",anchor="middle")}{text(1150,38,"Porto Moniz",16,"#bfead5",anchor="end")}'''
banner("madeira-guide.svg", "Madeira Tourist Guide", "Uma ilha, vários caminhos.", "Roteiros · Natureza · Descoberta", green, "#18423a", madeira, '''
.route { animation:draw 6s ease-in-out infinite; }
.place { animation:point 6s infinite; } .p2{animation-delay:.9s} .p3{animation-delay:1.8s} .p4{animation-delay:2.7s}
@keyframes draw { 0%,8%{stroke-dashoffset:1;opacity:1} 74%,92%{stroke-dashoffset:0;opacity:1} 100%{stroke-dashoffset:0;opacity:0} }
@keyframes point { 0%,10%{opacity:.35} 25%,92%{opacity:1} 100%{opacity:.35} }
''', "Percurso turístico conceptual e não cartográfico, com destinos ilustrativos da Madeira.", 38)

# Portfolio: CI/build pipeline, not the editor-and-browser composition of the site.
lilac = "#d2bff9"
steps = [(650,"Código","Next.js"),(829,"Build","Compilar"),(1008,"Deploy","Vercel")]
portfolio = ""
for i, (x, label, detail) in enumerate(steps):
    portfolio += rect(x, 70, 145, 92, "#282235", "#7d6a9c", 12)
    portfolio += f'<g class="deploy-stage d{i+1}">{dot(x+72,91,5,lilac)}{text(x+72,121,label,22,"#f1eafb",700,"middle")}{text(x+72,144,detail,15,"#c5b8df",550,"middle")}</g>'
    if i < 2: portfolio += line(x+145,117,x+179,117,"#9d87c6",2) + f'<circle class="deploy-flow f{i+1}" cx="{x+151}" cy="117" r="4" fill="{lilac}"/>'
portfolio += text(901,191,"Do código à publicação",17,"#bfaee0",600,"middle")
banner("portfolio.svg", "Portefólio pessoal", "Código que chega ao público.", "Next.js · GitHub · Vercel", lilac, "#392e4e", portfolio, '''
.deploy-stage { animation:stage 5.4s ease-in-out infinite backwards; } .d2{animation-delay:1.2s} .d3{animation-delay:2.4s}
.deploy-flow { animation:deliver 5.4s ease-in-out infinite; } .f2{animation-delay:1.2s}
@keyframes stage { 0%,12%{opacity:.45} 30%,87%{opacity:1} 100%{opacity:.45} }
@keyframes deliver { 0%,17%,95%,100%{opacity:0;transform:translateX(0)} 20%{opacity:1;transform:translateX(0)} 42%{opacity:1;transform:translateX(24px)} 48%{opacity:0;transform:translateX(24px)} }
''', "Ilustração conceptual da publicação de código Next.js através de compilação e deployment Vercel.")

# Game: cooperative objective, synchronized computers (not the same platforming view).
red = "#ffa0af"
zig = ""
for x, name, key, color, cls in [(653,"ZIG","E","#ffa0af","terminal-a"),(980,"ZAG","L","#ffc982","terminal-b")]:
    zig += rect(x, 45, 154, 104, "#331c28", color, 10)
    zig += rect(x+11, 57, 132, 58, "#1c1521", "#633b48", 5)
    zig += f'<g class="{cls}">{dot(x+27,75,5,color)}{line(x+37,75,x+115,75,color,3)}{line(x+27,89,x+88,89,color,3)}{line(x+27,100,x+107,100,color,3)}</g>'
    zig += text(x+10,139,name,16,"#f7dce2",700) + rect(x+112,121,29,25,"#4d2938",color,4) + text(x+126.5,139,key,17,color,700,"middle",True)
zig += f'''<g fill="none" stroke="#b86a7a" stroke-width="2"><path d="M807 95H873 M980 95H915"/></g>
<circle class="lock" cx="894" cy="96" r="25" fill="#63323d" stroke="{red}" stroke-width="2"/>
<path d="M885 96l6 6 13-15" stroke="#ffdce1" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
{rect(776,174,236,10,"#58303d",radius=5)}<rect class="sync" x="776" y="174" width="236" height="10" rx="5" fill="{red}"/>
{text(894,207,"Cooperação simultânea · 3 s",17,"#f3c1cd",600,"middle")}'''
banner("zig-zag.svg", "Agentes ZIG & ZAG", "Dois agentes, uma missão.", "Java · Greenfoot · Cooperação", red, "#48222d", zig, '''
.terminal-a,.terminal-b{animation:terminal 6s infinite backwards}.terminal-b{animation-delay:.45s}
.sync {transform-origin:776px 179px;animation:sync 6s linear infinite;}
.lock {animation:unlock 6s ease-in-out infinite;}
@keyframes terminal {0%,15%{opacity:.3}23%,90%{opacity:1}100%{opacity:.3}}
@keyframes sync {0%,19%{transform:scaleX(0)}70%,92%{transform:scaleX(1)}100%{transform:scaleX(0)}}
@keyframes unlock {0%,69%,100%{fill:#63323d}75%,93%{fill:#a94e5f}}
''', "Representação conceptual da mecânica cooperativa do terceiro nível: dois terminais ativados em simultâneo com E e L.", 39)

# SuperEDA: highlight the binary search algorithm itself.
amber = "#f6c478"
market = f'''<path d="M896 59L768 118M896 59L1024 118M1024 118L966 177M1024 118L1082 177" fill="none" stroke="#cda567" stroke-opacity=".5" stroke-width="2"/>
<path class="bst-route" d="M896 59L1024 118L966 177" fill="none" stroke="{amber}" stroke-width="3" stroke-dasharray="8 9" stroke-linecap="round"/>'''
for x, y, val, cls in [(896,59,5,"root"),(768,118,3,"left"),(1024,118,8,"right"),(966,177,7,"inserted"),(1082,177,9,"leaf")]:
    market += f'<g class="bst-node {cls}"><circle cx="{x}" cy="{y}" r="23" fill="#432f1e" stroke="{amber}" stroke-width="1.7"/>{text(x,y+7,str(val),20,"#ffebc4",700,"middle",True)}</g>'
market += rect(653, 42, 114, 40, "#36291f", "#cda567", 7) + text(710,68,"Inserir 7",16,amber,650,"middle",True)
market += text(646,210,"Exemplo BST por preço",17,"#dfb980",600)
banner("supereda.svg", "SuperEDA", "Organizar também é programar.", "C++ · Listas ligadas · BST", amber, "#4a341d", market, '''
.bst-route { animation:path 5.4s linear infinite; }
.root,.right{animation:visit 5.4s ease-in-out infinite backwards;}.right{animation-delay:.9s}.inserted{animation:insert 5.4s ease-in-out infinite;}
@keyframes path {to{stroke-dashoffset:-85}}
@keyframes visit {0%,100%{opacity:.68}20%,55%{opacity:1;filter:drop-shadow(0 0 5px #f6c478)} }
@keyframes insert {0%,40%{opacity:.18}63%,93%{opacity:1;filter:drop-shadow(0 0 6px #f6c478)}100%{opacity:.18}}
''', "Exemplo fictício de inserção numa árvore binária de pesquisa ordenada por preço.")

# EDA FC: players move between data structures, instead of an animated pitch.
lime = "#b8e889"
football = text(650,48,"Titulares (11)",18,lime,650) + text(650,147,"Suplentes (6)",18,lime,650)
for i in range(7):
    x = 650 + i * 68
    football += rect(x,62,54,49,"#263e29","#729454",7)
    if i == 6:
        football += text(x+27,94,"…",22,"#ccebb0",650,"middle")
    elif i != 4:
        football += dot(x+27,78,6,"#ccebb0") + rect(x+18,87,18,14,"#83ac5e",radius=4)
for i in range(5):
    x = 650 + i * 68
    football += rect(x,161,54,49,"#263e29","#729454",7)
    if i != 4:
        football += dot(x+27,177,6,"#ccebb0") + rect(x+18,186,18,14,"#83ac5e",radius=4)
football += f'''<path d="M949 158V116" stroke="{lime}" stroke-width="2" stroke-dasharray="4 5"/><path d="M944 122l5-7 5 7" fill="none" stroke="{lime}" stroke-width="2"/>
<g class="sub-player">{rect(922,161,54,49,"#476139",lime,7)}{dot(949,177,6,"#ecffca")}{rect(940,186,18,14,lime,radius=4)}</g>
{text(1153,188,"Substituição",15,"#cfe9b6",600,"end")}'''
banner("eda-fc.svg", "EDA FC", "Gerir a equipa, dentro do código.", "C++ · Arrays dinâmicos · Ficheiros", lime, "#293e27", football, '''
.sub-player { animation:sub 5s ease-in-out infinite; }
@keyframes sub {0%,14%{transform:translateY(0)}48%,87%{transform:translateY(-99px)}92%{opacity:1;transform:translateY(-99px)}96%{opacity:0;transform:translateY(-99px)}100%{opacity:0;transform:translateY(0)}}
''', "Representação conceptual da transferência de um jogador entre a lista de suplentes e a de titulares.")

# Airport: dots illuminate the stages of a flight's operation on a board.
blue = "#a4d3ff"
airport = text(650,48,"Operações aeroportuárias",19,"#dceeff",700)
ops=[("Aterragem",650),("Porta",780),("Embarque",910),("Partida",1040)]
for i,(label,x) in enumerate(ops):
    airport += rect(x,78,115,90,"#253b53","#6b9bca",11)
    airport += f'<g class="flight-stage flight-{i+1}">{dot(x+57.5,102,7,blue)}{text(x+57.5,137,label,16,"#e1f1ff",650,"middle")}</g>'
    if i<3: airport += line(x+115,123,x+130,123,"#91b6d6",2)
airport += rect(650,192,505,6,"#4a6b8a",radius=3) + f'<rect class="flight-progress" x="650" y="192" width="505" height="6" rx="3" fill="{blue}"/>'
banner("airport.svg", "Simulador de Aeroporto", "Cada operação tem uma ordem.", "Java · POO · Simulação", blue, "#233f5c", airport, '''
.flight-stage{animation:active 7.2s infinite backwards}.flight-2{animation-delay:1.7s}.flight-3{animation-delay:3.4s}.flight-4{animation-delay:5.1s}
.flight-progress{animation:progress 7.2s linear infinite;transform-origin:650px 195px;}
@keyframes active{0%,9%{opacity:.38}15%,38%{opacity:1;filter:drop-shadow(0 0 6px #9dcfff)}45%,100%{opacity:.38}}
@keyframes progress{0%{transform:scaleX(.04)}100%{transform:scaleX(1)}}
''', "Fluxo ilustrativo de etapas de operação aeroportuária: aterragem, porta, embarque e partida.", 38)

# Clinic: relational data model and its join, not a mock form.
teal = "#91e2d6"
clinic = f'''<g fill="none" stroke="#83c9bd" stroke-width="2"><path d="M813 65H878V113H914M813 162H878V113"/><path class="join-path" d="M813 65H878V113H914 M813 162H878V113H914" stroke="{teal}" stroke-width="3" stroke-dasharray="8 9" stroke-linecap="round"/></g>'''
for x,y,title,fields,w in [(647,38,"CRIANÇA",["id","registo"],166),(647,135,"SUBITEM",["id","tipo"],166),(914,82,"VALOR",["criança","subitem · valor"],241)]:
    clinic += rect(x,y,w,70,"#233c3c","#6daea1",8) + rect(x+1,y+1,w-2,24,"#345c57","none",7) + text(x+11,y+18,title,14,"#e2fff8",750,mono=True)
    clinic += text(x+11,y+43,fields[0],14,"#c8eadf",550,mono=True) + text(x+11,y+60,fields[1],14,"#c8eadf",550,mono=True)
clinic += f'<circle class="query" cx="878" cy="113" r="6" fill="{teal}"/>{text(1034,184,"Relacionar e consultar",16,"#bfeade",600,"middle")} '
banner("clinic.svg", "Gestão de clínica", "Dados com relações e estrutura.", "PHP · MariaDB · SQL · Docker", teal, "#1c4543", clinic, '''
.join-path{animation:flow 3.8s linear infinite}.query{animation:join 3.8s ease-in-out infinite}
@keyframes flow{to{stroke-dashoffset:-85}}@keyframes join{0%,100%{opacity:.4;r:4}55%{opacity:1;r:7}}
''', "Modelo relacional conceptual: valores associados a crianças e subitens; sem dados reais.")
