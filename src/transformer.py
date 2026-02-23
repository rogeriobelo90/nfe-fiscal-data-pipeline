class TransformadorNFe:

    def transformar(self, nota):
        """
        Recebe objeto NFe
        Retorna lista de dicionários (1 linha por item)
        """

        linhas = []

        for item in nota.itens:

            linha = {
                # ===== DADOS DA NOTA =====
                "numero_nota": nota.numero,
                "serie": nota.serie,
                "data_emissao": nota.data_emissao,
                "chave": nota.chave,
                "natureza_operacao": nota.natureza_operacao,

                # ===== EMITENTE =====
                "emitente_nome": nota.emitente_nome,
                "emitente_documento": nota.emitente_documento,
                "emitente_uf": nota.emitente_uf,

                # ===== DESTINATÁRIO =====
                "destinatario_nome": nota.destinatario_nome,
                "destinatario_documento": nota.destinatario_documento,
                "destinatario_uf": nota.destinatario_uf,

                # ===== TOTAIS =====
                "valor_total_nota": nota.valor_total_nota,
                "valor_total_icms": nota.valor_total_icms,

                # ===== ITEM =====
                "numero_item": item.numero_item,
                "codigo_produto": item.codigo,
                "descricao_produto": item.descricao,
                "ncm": item.ncm,
                "cfop": item.cfop,
                "unidade": item.unidade,
                "quantidade": item.quantidade,
                "valor_unitario": item.valor_unitario,
                "valor_total_item": item.valor_total,

                # ===== ICMS =====
                "cst_icms": item.cst_icms,
                "base_icms": item.base_icms,
                "aliquota_icms": item.aliquota_icms,
                "valor_icms": item.valor_icms,
                "valor_icms_st": item.valor_icms_st,

                # ===== PIS =====
                "cst_pis": item.cst_pis,
                "base_pis": item.base_pis,
                "aliquota_pis": item.aliquota_pis,
                "valor_pis": item.valor_pis,

                # ===== COFINS =====
                "cst_cofins": item.cst_cofins,
                "base_cofins": item.base_cofins,
                "aliquota_cofins": item.aliquota_cofins,
                "valor_cofins": item.valor_cofins,
            }

            linhas.append(linha)

        return linhas