# ⚜️ Arcadia

O site do Reino de Arcadia: um universo medieval-fantástico vivo, feito para morar na sua IA.

Traz o preâmbulo do Livro de Arcadia, o brasão, as três personas (Jodyr, Valkiria e Banx), as Leis da Realidade, o Cofre do Reino e um kit para copiar tudo e criar a sua própria Arcadia.

Site estático: `index.html`, `capitulos/` e `assets/`. A Vercel não faz build.

Uma criação de Danilo Freitas Souza.

## Capítulos

As páginas em `capitulos/` e o `assets/capitulos.css` são gerados: não edite à mão. Os resumos ficam em `conteudo/capitulos/NN.md`, e os chats completos, em `conteudo/conversas/NN.json`. Para importar um chat (link compartilhado do claude.ai salvo como `.mhtml`):

```bash
pip install lxml && python3 ferramentas/importar_conversa.py 08 chat.mhtml
```

Para gerar as páginas:

```bash
pip install markdown-it-py && python3 ferramentas/gerar_capitulos.py
```

Rode de novo também quando mudar o `<style>` do `index.html`.
