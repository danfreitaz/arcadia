#!/usr/bin/env python3
"""Gera /capitulos a partir de conteudo/capitulos/NN.md.

Uso: pip install markdown-it-py && python3 ferramentas/gerar_capitulos.py
Para um capítulo novo: crie o NN.md, acrescente a entrada em CAPS e rode de novo.
O visual vem do <style> do index.html, somado a ferramentas/capitulos.css.
"""
import hashlib, html, re
from pathlib import Path
from markdown_it import MarkdownIt

RAIZ = Path(__file__).resolve().parent.parent
ROM = ["", "I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII", "XIII", "XIV", "XV", "XVI", "XVII", "XVIII", "XIX", "XX"]

# número: (chamada do índice, desenho do medalhão em viewBox 0 0 100 100)
CAPS = {
    "02": ("O Rei corta o imposto pela metade, e três capelas do vale inventam outro no lugar. A verdade começa com duas galinhas.",
           # galinha
           '<path d="M26 47c2 20 14 29 28 29 15 0 24-11 24-27l3-15-15 12c-9 6-18 5-22-3-2-9-4-15-11-15-6 0-9 5-8 11z"/><path d="M25 38l-7 4 7 4M28 28c-2-5 2-7 4-4 1-5 6-4 6 0 4-2 6 2 3 5M27 47c-4 3-3 8 0 8M46 54c6 8 16 8 22 0M48 76v9m-5 0h10M59 75v10m-5 0h10"/><circle cx="33" cy="37" r="1.6" fill="currentColor"/>'),
    "03": ("Disfarçado de aprendiz de relojoeiro, o Rei vai a um casamento no vale. No caminho há uma cabra, um pedido de desculpas e uma lua fora do lugar.",
           # relógio com passarinho
           '<path d="M24 46l26-24 26 24M30 42v36h40V42M30 78h40"/><circle cx="50" cy="60" r="12"/><path d="M50 52v8l6 4M50 45v3M50 72v3M35 60h3M62 60h3M40 78v9M60 78v9"/><path d="M43 37c1-5 6-7 10-4l5 0-4 3c0 4-6 6-11 1zM43 37l-5-1"/><circle cx="40" cy="88" r="2" fill="currentColor"/><circle cx="60" cy="88" r="2" fill="currentColor"/>'),
    "04": ("Alguém está secando rios para vender água. Para trazê-los de volta, é preciso reacender nove runas e puxar a mesma corda.",
           # lua sobre o rio
           '<path d="M62 20a19 19 0 1 0 8 31 16 16 0 0 1-8-31z"/><path d="M16 64c8-6 14-6 22 0s14 6 22 0 14-6 24 0M22 74c7-5 12-5 19 0s12 5 19 0 12-5 18 0M32 84c6-4 9-4 15 0s10 4 15 0"/><path d="M28 30v6M25 33h6M78 34v4M76 36h4"/>'),
    "05": ("Falta remédio no hospital e dinheiro no cofre. Banx parte prometendo o dia da volta, e o castelo conta os dias na muralha.",
           # tracinhos na muralha
           '<path d="M18 72V30h10v8h10v-8h10v8h10v-8h10v8h14v34zM18 72h64"/><path d="M29 48v15M35 48v15M41 48v15M47 48v15M25 61l26-11M59 48v15M65 48v15M71 48v15"/>'),
    "06": ("Os culpados pela seca são julgados diante de quem perdeu tudo. Cinco rios ainda faltam, e cada um espera um gesto do seu povo.",
           # caneca e gota
           '<path d="M28 46h38v30c0 5-4 8-9 8H37c-5 0-9-3-9-8zM66 52h6c6 0 9 4 9 9s-3 10-9 10h-6"/><path d="M28 56c6-4 11-4 18 0s13 4 20 0"/><path d="M47 14c6 8 9 12 9 17a9 9 0 0 1-18 0c0-5 3-9 9-17z"/>'),
    "07": ("O Torneio de Arcadia tem um campeão, uma ponte cai por cartas que ninguém leu e, debaixo do riacho, dorme um navio de trezentos anos.",
           # navio
           '<path d="M18 62h64l-9 17H28zM50 62V18M50 22c14 5 20 16 20 32H50M46 28C36 34 30 43 29 54h17M50 18l10 3-10 3"/><path d="M14 86c7-4 11-4 18 0s11 4 18 0 11-4 18 0 11 4 18 0"/><circle cx="40" cy="70" r="1.8" fill="currentColor"/><circle cx="50" cy="70" r="1.8" fill="currentColor"/><circle cx="60" cy="70" r="1.8" fill="currentColor"/>'),
}

md = MarkdownIt("commonmark").enable("table")


def medalhao(n):
    return ('<svg class="med" viewBox="0 0 100 100" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" '
            'stroke-linejoin="round" aria-hidden="true"><circle cx="50" cy="50" r="46" stroke-width=".8" stroke-dasharray="1 4"/>'
            f'<g transform="translate(9 8) scale(.82)">{CAPS[n][1]}</g></svg>')


def pagina(titulo, descricao, corpo, atual, topo=""):
    nav = '<a class="mk" href="/" aria-label="Início"></a><a href="/">Início</a>'
    nav += f'<a href="/capitulos"{ATUAL if atual == "indice" else ""}>Capítulos</a>'
    for n in CAPS:
        nav += f'<a href="/capitulos/{n}"{ATUAL if atual == n else ""} title="{html.escape(titulos[n])}">{ROM[int(n)]}</a>'
    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{html.escape(titulo)}</title>
<meta name="description" content="{html.escape(descricao)}">
<meta property="og:title" content="{html.escape(titulo)}">
<meta property="og:description" content="{html.escape(descricao)}">
<meta property="og:image" content="/assets/brasao.jpg">
{cabeca}
<link rel="stylesheet" href="/assets/capitulos.css?v={versao}">
</head>
<body>
<div id="prg"></div>
{topo}<nav class="nv" aria-label="Capítulos">{nav}</nav>
<main>
{corpo}
</main>
<footer><img src="/assets/brasao.jpg" alt=""><p>Arcadia</p><small>Uma criação de Danilo Freitas Souza</small></footer>
<script>addEventListener("scroll",()=>{{const h=document.documentElement;document.getElementById("prg").style.width=h.scrollTop/(h.scrollHeight-h.clientHeight)*100+"%"}},{{passive:true}});document.querySelector(".nv .on")?.scrollIntoView({{block:"nearest",inline:"center"}})</script>
</body>
</html>
"""


ATUAL = ' class="on" aria-current="page"'
index = (RAIZ / "index.html").read_text(encoding="utf-8")
css = re.search(r"<style>\n?(.*?)</style>", index, re.S)[1].replace("url(assets/", "url(/assets/")
css += (RAIZ / "ferramentas/capitulos.css").read_text(encoding="utf-8")
versao = hashlib.sha256(css.encode()).hexdigest()[:8]
cabeca = "\n".join(re.findall(r'<link rel="(?:icon|stylesheet)"[^\n]*', index))
(RAIZ / "assets/capitulos.css").write_text(css, encoding="utf-8")

titulos, aberturas, textos = {}, {}, {}
for n in CAPS:
    fonte = (RAIZ / f"conteudo/capitulos/{n}.md").read_text(encoding="utf-8").strip()
    m = re.match(r"# Capítulo \d+ — (.+?)\n+((?:>.*\n)+)", fonte)
    titulos[n], aberturas[n] = m[1].strip(), md.render(m[2])
    t = md.render(fonte[m.end():])
    t = re.sub(r"<h2>(\S+) (.*?)</h2>", r'<h2><span class="ico" aria-hidden="true">\1</span>\2</h2>', t)
    textos[n] = t.replace("<table>", '<div class="tw"><table>').replace("</table>", "</table></div>")

saida = RAIZ / "capitulos"
saida.mkdir(exist_ok=True)
itens = "".join(
    f'<li><a href="/capitulos/{n}">{medalhao(n)}<div><small>Capítulo {ROM[int(n)]}</small><h2>{titulos[n]}</h2><p>{CAPS[n][0]}</p></div></a></li>\n'
    for n in CAPS)
topo = ('<header class="cap-top"><div class="rays"></div><p class="kick">Livro de Arcadia</p><h1>Capítulos</h1>'
        '<p>A história do reino, na ordem em que aconteceu.</p></header>\n')
(saida / "index.html").write_text(pagina("Capítulos · Arcadia", "A história do Reino de Arcadia, capítulo a capítulo.",
    f'<section class="folio"><ol class="tomo">\n{itens}</ol></section>', "indice", topo), encoding="utf-8")

ns = list(CAPS)
for i, n in enumerate(ns):
    vira = ""
    if i:
        vira += f'<a href="/capitulos/{ns[i-1]}"><span>Capítulo anterior</span>{titulos[ns[i-1]]}</a>'
    if i + 1 < len(ns):
        vira += f'<a class="prox" href="/capitulos/{ns[i+1]}"><span>Próximo capítulo</span>{titulos[ns[i+1]]}</a>'
    corpo = (f'<article class="folio"><header class="cap-hd">{medalhao(n)}<span class="cap-n">Capítulo {ROM[int(n)]}</span>'
             f'<h1>{titulos[n]}</h1>{aberturas[n]}</header>\n<div class="txt">\n{textos[n]}</div>\n'
             f'<nav class="vira" aria-label="Outros capítulos">{vira}</nav></article>')
    (saida / f"{n}.html").write_text(pagina(f"{titulos[n]} · Arcadia", CAPS[n][0], corpo, n), encoding="utf-8")
print(len(ns), "capítulos gerados")
