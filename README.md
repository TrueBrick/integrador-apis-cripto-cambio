# 🔗 Integrador de APIs — Cripto x Câmbio

Projeto do Bloco 2 (HTTP e APIs) do Ciclo 2 — cruza duas APIs públicas independentes pra gerar um relatório validado do preço do Bitcoin em reais.

## O que faz

1. Busca o preço do Bitcoin em USD e BRL direto na **CoinGecko**.
2. Busca a taxa de câmbio USD → BRL numa API de câmbio independente (**open.er-api.com**).
3. Calcula o preço em BRL cruzando USD × taxa, e compara com o valor nativo da CoinGecko.
4. Gera um relatório com a diferença entre as duas fontes e salva em `relatorio_cripto_cambio.txt`.

## Por que duas fontes

Uma API sozinha não tem como se autoconferir. Cruzar duas fontes independentes é uma validação real de que os dados fazem sentido — se a diferença for grande, é sinal de alerta; se for pequena (spread normal de câmbio/cripto), os dados são confiáveis.

## Como rodar

```bash
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install requests
python integrador_apis.py
```

## Conceitos aplicados

- Consumo de múltiplas APIs REST públicas (sem autenticação)
- Cruzamento e validação de dados entre fontes independentes
- Funções de responsabilidade única (`buscar_preco_cripto`, `buscar_taxa_cambio`, `montar_relatorio`, `salvar_relatorio`)
- Guard de status HTTP em cada requisição
- Persistência de relatório em arquivo `.txt`

## Arquitetura

Ver [`ARQUITETURA.md`](./ARQUITETURA.md) para o fluxo completo e as decisões de projeto.

---

*Projeto do Diário Técnico DevOS-Rodrigo — Bloco 2 (HTTP e APIs) / Ciclo 2 — Web e Backend.*
