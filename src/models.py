from dataclasses import dataclass, field
from typing import List


@dataclass
class ItemNFe:
    numero_item: str
    codigo: str
    descricao: str
    ncm: str
    cfop: str
    unidade: str
    quantidade: float
    valor_unitario: float
    valor_total: float

    # ICMS
    cst_icms: str
    base_icms: float
    aliquota_icms: float
    valor_icms: float
    valor_icms_st: float

    # PIS
    cst_pis: str
    base_pis: float
    aliquota_pis: float
    valor_pis: float

    # COFINS
    cst_cofins: str
    base_cofins: float
    aliquota_cofins: float
    valor_cofins: float


@dataclass
class NFe:
    natureza_operacao: str
    modelo: str
    numero: str
    serie: str
    data_emissao: str
    chave: str

    emitente_nome: str
    emitente_documento: str
    emitente_ie: str
    emitente_municipio: str
    emitente_uf: str

    destinatario_nome: str
    destinatario_documento: str
    destinatario_ie: str
    destinatario_municipio: str
    destinatario_uf: str

    valor_total_nota: float
    valor_total_icms: float

    itens: List[ItemNFe] = field(default_factory=list)