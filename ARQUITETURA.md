# 🏗️ Arquitetura — Integrador de APIs (Cripto x Câmbio)

Projeto do API 04 (Bloco 2 — HTTP e APIs). Consulta duas fontes de dados independentes e cruza os resultados pra validar consistência, gerando um relatório final.

## Fluxo do projeto

```
CoinGecko (preço BTC USD/BRL)  ─┐
                                  ├──▶  integrador_apis.py  ──▶  relatorio_cripto_cambio.txt
open.er-api.com (câmbio USD→BRL)─┘        (cruzamento)              (saída/entrega)
```

Pipeline de 4 etapas, cada uma isolada em função própria:

1. **Buscar** o preço do BTC em USD e BRL nativo (`buscar_preco_cripto`).
2. **Buscar** a taxa de câmbio USD → BRL, fonte independente (`buscar_taxa_cambio`).
3. **Cruzar**: calcular BRL = USD × taxa, e comparar com o BRL nativo (`montar_relatorio`).
4. **Entregar**: persistir o relatório em `.txt` (`salvar_relatorio`).

## Por que duas fontes, não uma

Uma API sozinha não tem como se autoconferir. Cruzando CoinGecko (preço) com uma API de câmbio independente, o projeto consegue **validar** se o preço em BRL bate com o esperado — e não só assumir que está certo.

## Fontes usadas

| Fonte | O que fornece | Autenticação |
|---|---|---|
| `api.coingecko.com` | Preço do BTC em USD e BRL | Nenhuma |
| `open.er-api.com` | Taxa de câmbio USD → BRL | Nenhuma |

## Processamento — `integrador_apis.py`

- **`buscar_preco_cripto()` / `buscar_taxa_cambio()`:** cada uma isolada, com guard `if resposta.status_code == 200:` — se uma fonte falhar, não quebra o script inteiro.
- **`montar_relatorio()`:** calcula o preço cruzado (`preco_usd * taxa_usd_brl`), a diferença absoluta e percentual contra o valor nativo.
- **`salvar_relatorio()`:** persiste o texto formatado em arquivo, mesmo padrão do Dia 28/29.
- **`main()` + `if __name__ == "__main__":`** orquestra tudo, só roda se as duas fontes responderem.

## Saída — `relatorio_cripto_cambio.txt`

Preço em USD, taxa de câmbio, preço calculado, preço nativo e a diferença percentual entre as duas fontes.

## Como rodar

```bash
python integrador_apis.py
```

## Decisões de projeto

- **Funções de responsabilidade única por fonte:** se uma API mudar de formato, só a função correspondente precisa de ajuste.
- **Guard de status em cada busca, não só no final:** falha numa fonte não deve derrubar o script sem explicação.
- **Diferença percentual, não só absoluta:** contexto real (0.84% é normal; 20% seria bug) importa mais que o número cru.

## Próximos passos (evolução)

- Trocar `.txt` por JSON estruturado, reaproveitável por outro programa.
- Adicionar mais de um ativo cripto no mesmo relatório.
- Este é o ponto de partida natural pro Bloco 3 — expor esse relatório como uma rota de API própria em FastAPI.

---

*Nota de arquitetura — API 04, Diário Técnico DevOS-Rodrigo.*
