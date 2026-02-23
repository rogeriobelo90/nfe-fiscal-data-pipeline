import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

import streamlit as st
import tempfile
import os

from src.extractor import ExtratorNFe
from src.transformer import TransformadorNFe
from src.loader import CarregadorCSV


st.set_page_config(page_title="Processador de NFe", layout="wide")

st.title("📄 Processador de XML - NF-e")

st.write("Faça upload dos arquivos XML para processar.")

arquivos = st.file_uploader(
    "Selecione os XMLs",
    type=["xml"],
    accept_multiple_files=True
)

if arquivos:

    extrator = ExtratorNFe()
    transformador = TransformadorNFe()
    carregador = CarregadorCSV()

    todas_linhas = []

    for arquivo in arquivos:

        with tempfile.NamedTemporaryFile(delete=False, suffix=".xml") as tmp:
            tmp.write(arquivo.read())
            caminho_tmp = Path(tmp.name)

        nota = extrator.extrair(caminho_tmp)
        linhas = transformador.transformar(nota)

        todas_linhas.extend(linhas)

        os.unlink(caminho_tmp)

    if todas_linhas:

        caminho_saida = Path("saida_ui.csv")
        carregador.salvar(todas_linhas, caminho_saida)

        with open(caminho_saida, "rb") as f:
            st.download_button(
                label="📥 Baixar CSV Processado",
                data=f,
                file_name="nfe_processadas.csv",
                mime="text/csv"
            )

        st.success("Processamento concluído com sucesso!")

    else:
        st.warning("Nenhum dado encontrado nos arquivos.")