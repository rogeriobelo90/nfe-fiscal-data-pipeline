import xml.etree.ElementTree as ET
from pathlib import Path

from src.models import NFe, ItemNFe
from src.utils import (
    buscar_texto,
    buscar_numero,
    buscar_primeiro_existente,
    formatar_cnpj_cpf,
)


class ExtratorNFe:

    def __init__(self):
        self.ns = {"ns": "http://www.portalfiscal.inf.br/nfe"}

    def extrair(self, caminho_xml: Path):

        tree = ET.parse(caminho_xml)
        root = tree.getroot()

        inf = root.find(".//ns:infNFe", self.ns)

        ide = inf.find("ns:ide", self.ns)
        emit = inf.find("ns:emit", self.ns)
        dest = inf.find("ns:dest", self.ns)
        total = inf.find("ns:total/ns:ICMSTot", self.ns)

        # ===============================
        # DADOS GERAIS
        # ===============================

        natureza = buscar_texto(ide, "ns:natOp", self.ns)
        modelo = buscar_texto(ide, "ns:mod", self.ns)
        numero = buscar_texto(ide, "ns:nNF", self.ns)
        serie = buscar_texto(ide, "ns:serie", self.ns)
        data_emissao = buscar_texto(ide, "ns:dhEmi", self.ns)

        chave = buscar_texto(root, ".//ns:chNFe", self.ns)

        # ===============================
        # EMITENTE
        # ===============================

        doc_emit = buscar_texto(emit, "ns:CNPJ", self.ns) or \
                   buscar_texto(emit, "ns:CPF", self.ns)

        emitente_documento = formatar_cnpj_cpf(doc_emit)

        # ===============================
        # DESTINATÁRIO
        # ===============================

        doc_dest = buscar_texto(dest, "ns:CNPJ", self.ns) or \
                   buscar_texto(dest, "ns:CPF", self.ns)

        destinatario_documento = formatar_cnpj_cpf(doc_dest)

        # ===============================
        # NOTA
        # ===============================

        nota = NFe(
            natureza_operacao=natureza,
            modelo=modelo,
            numero=numero,
            serie=serie,
            data_emissao=data_emissao,
            chave=chave,

            emitente_nome=buscar_texto(emit, "ns:xNome", self.ns),
            emitente_documento=emitente_documento,
            emitente_ie=buscar_texto(emit, "ns:IE", self.ns),
            emitente_municipio=buscar_texto(emit, "ns:enderEmit/ns:xMun", self.ns),
            emitente_uf=buscar_texto(emit, "ns:enderEmit/ns:UF", self.ns),

            destinatario_nome=buscar_texto(dest, "ns:xNome", self.ns),
            destinatario_documento=destinatario_documento,
            destinatario_ie=buscar_texto(dest, "ns:IE", self.ns),
            destinatario_municipio=buscar_texto(dest, "ns:enderDest/ns:xMun", self.ns),
            destinatario_uf=buscar_texto(dest, "ns:enderDest/ns:UF", self.ns),

            valor_total_nota=buscar_numero(total, "ns:vNF", self.ns),
            valor_total_icms=buscar_numero(total, "ns:vICMS", self.ns),
        )

        # ===============================
        # ITENS
        # ===============================

        for det in inf.findall("ns:det", self.ns):

            prod = det.find("ns:prod", self.ns)

            # ICMS
            icms = det.find("ns:imposto/ns:ICMS", self.ns)
            icms_grupo = None
            if icms is not None:
                for filho in icms:
                    icms_grupo = filho
                    break

            # PIS
            pis = det.find("ns:imposto/ns:PIS", self.ns)
            pis_grupo = None
            if pis is not None:
                for filho in pis:
                    pis_grupo = filho
                    break

            # COFINS
            cofins = det.find("ns:imposto/ns:COFINS", self.ns)
            cofins_grupo = None
            if cofins is not None:
                for filho in cofins:
                    cofins_grupo = filho
                    break

            item = ItemNFe(
                numero_item=det.attrib.get("nItem", ""),
                codigo=buscar_texto(prod, "ns:cProd", self.ns),
                descricao=buscar_texto(prod, "ns:xProd", self.ns),
                ncm=buscar_texto(prod, "ns:NCM", self.ns),
                cfop=buscar_texto(prod, "ns:CFOP", self.ns),
                unidade=buscar_texto(prod, "ns:uCom", self.ns),
                quantidade=buscar_numero(prod, "ns:qCom", self.ns),
                valor_unitario=buscar_numero(prod, "ns:vUnCom", self.ns),
                valor_total=buscar_numero(prod, "ns:vProd", self.ns),

                cst_icms=buscar_texto(icms_grupo, "ns:CST", self.ns) or
                         buscar_texto(icms_grupo, "ns:CSOSN", self.ns),
                base_icms=buscar_numero(icms_grupo, "ns:vBC", self.ns),
                aliquota_icms=buscar_numero(icms_grupo, "ns:pICMS", self.ns),
                valor_icms=buscar_numero(icms_grupo, "ns:vICMS", self.ns),
                valor_icms_st=buscar_numero(icms_grupo, "ns:vICMSST", self.ns),

                cst_pis=buscar_texto(pis_grupo, "ns:CST", self.ns),
                base_pis=buscar_numero(pis_grupo, "ns:vBC", self.ns),
                aliquota_pis=buscar_numero(pis_grupo, "ns:pPIS", self.ns),
                valor_pis=buscar_numero(pis_grupo, "ns:vPIS", self.ns),

                cst_cofins=buscar_texto(cofins_grupo, "ns:CST", self.ns),
                base_cofins=buscar_numero(cofins_grupo, "ns:vBC", self.ns),
                aliquota_cofins=buscar_numero(cofins_grupo, "ns:pCOFINS", self.ns),
                valor_cofins=buscar_numero(cofins_grupo, "ns:vCOFINS", self.ns),
            )

            nota.itens.append(item)

        return nota