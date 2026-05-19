import os
import requests

anos = [2023, 2024, 2025]

headers = {
    "User-Agent": "Mozilla/5.0"
}

urls = {
    2023: "https://www.camara.leg.br/cotas/Ano-2023.csv",
    2024: "https://www.camara.leg.br/cotas/Ano-2024.csv",
    2025: "https://www.camara.leg.br/cotas/Ano-2025.csv"
}

os.makedirs("data", exist_ok=True)

for ano in anos:

    url = urls[ano]

    print(f"\nBaixando {ano}")
    print(url)

    try:

        resposta = requests.get(
            url,
            headers=headers,
            timeout=90
        )

        print("Status:", resposta.status_code)

        if resposta.status_code == 200:

            caminho = f"data/Ano-{ano}.csv"

            with open(caminho, "wb") as f:
                f.write(resposta.content)

            print("Arquivo salvo com sucesso")

        else:
            print("Falhou")

    except Exception as e:
        print(e)