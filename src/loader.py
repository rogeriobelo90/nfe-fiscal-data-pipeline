import csv
from pathlib import Path


class CarregadorCSV:

    def salvar(self, linhas, caminho_saida: Path):

        if not linhas:
            print("Nenhum dado para salvar.")
            return

        campos = linhas[0].keys()

        with open(caminho_saida, mode="w", newline="", encoding="utf-8") as arquivo:

            writer = csv.DictWriter(arquivo, fieldnames=campos)
            writer.writeheader()
            writer.writerows(linhas)

        print(f"Arquivo salvo em: {caminho_saida}")