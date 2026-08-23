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

## Decisões e aprendizados

> Projeto de estudo do meu percurso de transição para engenharia de software. As decisões abaixo foram registradas no meu diário técnico no dia em que o projeto foi construído.

- **Cruzar, não concatenar.** O valor do projeto não está em consumir duas APIs, está em usar uma para conferir a outra. Na execução registrada, a diferença entre as fontes ficou em 0,84% — consistente com o spread normal de câmbio. Uma diferença grande seria o sinal de alerta que o relatório existe para dar.
- **Uma função por fonte, para isolar impacto.** Se a CoinGecko mudar o formato da resposta amanhã, só `buscar_preco_cripto()` precisa mudar; `buscar_taxa_cambio()`, `montar_relatorio()` e `salvar_relatorio()` não percebem.
- **Guard de `status_code` dentro de cada busca, não só no fim.** Cada função confere a própria resposta antes de devolver dado. Assim uma fonte fora do ar produz uma mensagem clara em vez de derrubar o script com um `KeyError` três passos depois.
- **`main()` só monta o relatório se as duas fontes responderam.** Relatório pela metade é pior que relatório nenhum, porque parece completo.
- **`encoding="utf-8"` ao salvar.** O relatório tem acento e cifrão; sem declarar o encoding, o arquivo sai corrompido dependendo do sistema.

### O que quebrou no caminho

Criei o arquivo `.py` dentro da pasta `venv/` sem querer — e não foi a primeira vez. O terminal estava na pasta certa; o problema era qual pasta estava selecionada no Explorer do VS Code na hora de criar o arquivo. São dois sistemas de navegação independentes, e eu vinha tratando como se fossem um só.
