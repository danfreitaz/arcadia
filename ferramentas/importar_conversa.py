#!/usr/bin/env python3
"""Converte chats do claude.ai (link compartilhado, salvo como .mhtml) em conteudo/conversas/NN.json.

Uso: pip install lxml && python3 ferramentas/importar_conversa.py NN parte1.mhtml [parte2.mhtml ...]
Ficam de fora só os trechos técnicos: mensagens OFF, avisos "Fora da história", pedidos de formato e o FIM.
"""
import email, html, json, re, sys
from email import policy
from pathlib import Path
import lxml.html

RAIZ = Path(__file__).resolve().parent.parent
# Mensagens técnicas que não têm marca própria: {"NN-parte": {posições no chat}}
CORTES = {
    "01-1": {*range(7, 24), *range(85, 90), 111, 112, 113},
    "01-2": {133, 134, 595, 759, 1055, 1059, 1257, 1258},
    "01-3": {27, 133, 417},
    "02-1": {*range(41, 45)},
    "03-1": {3, 307},
}
TECNICO = re.compile(r"^\W*(fora da hist[óo]ria|OFF detectado|ON$|combinado: deixo O Grifo|\(combinado —|um instante, Majestade: vou reler os cap"
                     r"|\(Deixei em segredo para a escolha|O Cap[íi]tulo \d+ .{3,60} est[áa] pronto|Só falta a apar[êe]ncia do Rei: n[ãa]o achei"
                     r"|Se tiver a imagem oficial|Se o gerador cortar)", re.I)
MANTER = {"p", "blockquote", "strong", "em", "br", "ul", "ol", "li", "code", "pre", "h2", "h3", "h4",
          "table", "thead", "tbody", "tr", "th", "td"}


def limpo(e):
    """HTML do elemento só com as tags de texto, sem atributos."""
    if not isinstance(e.tag, str) or e.tag in ("button", "svg", "style", "script"):
        return ""
    if e.tag == "pre":
        return f"<pre>{html.escape(e.text_content().strip())}</pre>"
    dentro = html.escape(e.text or "", False) + "".join(limpo(c) + html.escape(c.tail or "", False) for c in e)
    if e.tag == "br":
        return "<br>"
    return f"<{e.tag}>{dentro}</{e.tag}>" if e.tag in MANTER else dentro


def resposta(bloco):
    # As partes técnicas vêm separadas da cena por um <hr>; sem ele, caem do aviso até a próxima narração.
    partes, atual = [], []
    for e in bloco:
        if e.tag == "hr":
            partes.append(atual); atual = []
        else:
            atual.append(e)
    partes.append(atual)
    saida = []
    for parte in partes:
        cortando = False
        for e in parte:
            texto = e.text_content().strip()
            if e.tag == "blockquote":
                cortando = False
            elif TECNICO.match(texto):
                # avisos de uma frase só não derrubam o que vem depois
                if re.match(r"^\W*(ON$|\(|um instante|só falta|se tiver|se o gerador)", texto, re.I):
                    continue
                cortando = True
            if not cortando and texto:
                h = limpo(e).strip()
                saida.append(h if h.startswith("<") else f"<p>{h}</p>")
    return "\n".join(saida)


def ler(arquivo, chave):
    msg = email.message_from_bytes(Path(arquivo).read_bytes(), policy=policy.default)
    pagina = next(p for p in msg.walk() if p.get_content_type() == "text/html").get_payload(decode=True)
    doc = lxml.html.fromstring(pagina, parser=lxml.html.HTMLParser(encoding="utf-8"))
    turnos, cortadas = [], 0
    linhas = doc.xpath("//article[@data-transcript-row]")
    total = int(linhas[0].get("aria-setsize"))
    assert [int(a.get("aria-posinset")) for a in linhas] == list(range(1, total + 1)), f"{arquivo}: chat incompleto"
    for i, a in enumerate(linhas, 1):
        if i in CORTES.get(chave, ()):
            cortadas += 1
            continue
        if a.get("data-perf-row") == "human":
            ps = [p.text_content().strip() for b in a.xpath('.//*[@data-testid="user-message"]') for p in b]
            texto = "\n\n".join(p for p in ps if p)
            if re.match(r"^(FIM|off\b.*)$", texto, re.S | re.I if texto[:3].lower() == "off" else 0):
                cortadas += 1
            elif texto:
                turnos.append({"rei": texto})
        else:
            h = "\n".join(filter(None, (resposta(b) for b in a.xpath('.//*[contains(@class,"standard-markdown")]'))))
            if h:
                turnos.append({"cena": h})
            else:
                cortadas += 1
    print(f"{chave}: {len(turnos)} de {total} mensagens ({cortadas} técnicas)")
    return turnos


if __name__ == "__main__":
    n, arquivos = sys.argv[1], sys.argv[2:]
    partes = [ler(a, f"{n}-{i}") for i, a in enumerate(arquivos, 1)]
    destino = RAIZ / f"conteudo/conversas/{n}.json"
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(json.dumps(partes, ensure_ascii=False, indent=0), encoding="utf-8")
