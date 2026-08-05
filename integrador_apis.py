import requests

def buscar_preco_cripto():
    url = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd,brl"
    resposta = requests.get(url)
    if resposta.status_code == 200:
        dados = resposta.json()
        return dados["bitcoin"]["usd"], dados["bitcoin"]["brl"]
    else:
        print(f"Falha ao buscar cripto. Status: {resposta.status_code}")
        return None, None

def buscar_taxa_cambio():
    url = "https://open.er-api.com/v6/latest/USD"
    resposta = requests.get(url)
    if resposta.status_code == 200:
        dados = resposta.json()
        return dados["rates"]["BRL"]
    else:
        print(f"Falha ao buscar câmbio. Status: {resposta.status_code}")
        return None

def montar_relatorio(preco_usd, preco_brl_nativo, taxa_usd_brl):
    preco_brl_calculado = preco_usd * taxa_usd_brl
    diferenca = abs(preco_brl_calculado - preco_brl_nativo)
    diferenca_percentual = (diferenca / preco_brl_nativo) * 100

    relatorio = f"""=== Relatório: Bitcoin via 2 fontes cruzadas ===

Preço BTC (CoinGecko, USD): $ {preco_usd:,.2f}
Taxa de câmbio USD -> BRL (open.er-api.com): R$ {taxa_usd_brl:.4f}

Preço BTC calculado (USD x taxa): R$ {preco_brl_calculado:,.2f}
Preço BTC nativo (CoinGecko, BRL): R$ {preco_brl_nativo:,.2f}

Diferença entre as fontes: R$ {diferenca:,.2f} ({diferenca_percentual:.2f}%)
"""
    return relatorio

def salvar_relatorio(relatorio):
    with open("relatorio_cripto_cambio.txt", "w", encoding="utf-8") as arquivo:
        arquivo.write(relatorio)

def main():
    preco_usd, preco_brl_nativo = buscar_preco_cripto()
    taxa_usd_brl = buscar_taxa_cambio()

    if preco_usd and taxa_usd_brl:
        relatorio = montar_relatorio(preco_usd, preco_brl_nativo, taxa_usd_brl)
        print(relatorio)
        salvar_relatorio(relatorio)
    else:
        print("Não foi possível gerar o relatório — alguma fonte falhou.")

if __name__ == "__main__":
    main()
