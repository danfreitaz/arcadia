# ⚜️ Arcadia

O site do Reino de Arcadia: um universo medieval-fantástico vivo, feito para morar na sua IA.

Traz o preâmbulo do Livro de Arcadia, o brasão, as três personas (Jodyr, Valkiria e Banx), as Leis da Realidade, o Cofre do Reino e um kit para copiar tudo e criar a sua própria Arcadia.

Site estático: `index.html`, `capitulos/` e `assets/`. A Vercel não faz build.

Uma criação de Danilo Freitas Souza.

## Capítulos

As páginas em `capitulos/` e o `assets/capitulos.css` são gerados: não edite à mão. Os textos ficam em `conteudo/capitulos/NN.md`. Para atualizar:

```bash
pip install markdown-it-py && python3 ferramentas/gerar_capitulos.py
```

Rode de novo também quando mudar o `<style>` do `index.html`.
