import re


def texto(elemento):
    """Retorna texto ou string vazia."""
    if elemento is None or elemento.text is None:
        return ""
    return elemento.text.strip()


def numero(elemento):
    """Retorna float seguro."""
    valor = texto(elemento)
    if not valor:
        return 0.0
    try:
        return float(valor.replace(",", "."))
    except ValueError:
        return 0.0


def buscar_texto(parent, caminho, ns):
    """Busca texto com namespace."""
    if parent is None:
        return ""
    return texto(parent.find(caminho, ns))


def buscar_numero(parent, caminho, ns):
    """Busca número com namespace."""
    if parent is None:
        return 0.0
    return numero(parent.find(caminho, ns))


def buscar_primeiro_existente(parent, caminhos, ns):
    """
    Recebe lista de caminhos e retorna
    o primeiro valor encontrado.
    """
    if parent is None:
        return None

    for caminho in caminhos:
        elemento = parent.find(caminho, ns)
        if elemento is not None:
            return elemento
    return None


def formatar_cnpj_cpf(valor):
    """Formata CPF ou CNPJ automaticamente."""
    if not valor:
        return ""

    valor = re.sub(r"\D", "", valor)

    if len(valor) == 14:
        return f"{valor[:2]}.{valor[2:5]}.{valor[5:8]}/{valor[8:12]}-{valor[12:]}"
    elif len(valor) == 11:
        return f"{valor[:3]}.{valor[3:6]}.{valor[6:9]}-{valor[9:]}"
    else:
        return valor