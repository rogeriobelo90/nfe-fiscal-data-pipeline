from pathlib import Path

from src.extractor import ExtratorNFe
from src.transformer import TransformadorNFe
from src.loader import CarregadorCSV


def main():

    pasta_xml = Path("xmls")
    pasta_saida = Path("saida")
    pasta_saida.mkdir(exist_ok=True)

    extrator = ExtratorNFe()
    transformador = TransformadorNFe()
    carregador = CarregadorCSV()

    todas_linhas = []

    for arquivo in pasta_xml.glob("*.xml"):

        print(f"Processando: {arquivo.name}")

        nota = extrator.extrair(arquivo)
        linhas = transformador.transformar(nota)

        todas_linhas.extend(linhas)

    caminho_saida = pasta_saida / "nfe_processadas.csv"
    carregador.salvar(todas_linhas, caminho_saida)


if __name__ == "__main__":
    main()