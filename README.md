# 🐍 Pipeline ETL – Processamento de XML NFe

## 🎯 Objetivo

Desenvolver um pipeline de dados em Python para extração, transformação e estruturação de arquivos XML de Nota Fiscal Eletrônica (NFe), com foco em organização fiscal, análise tributária e preparação de dados para BI.

O projeto tem como objetivo transformar documentos fiscais técnicos (XML) em uma base estruturada e analisável, reduzindo trabalho manual e aumentando confiabilidade das informações.

---

## 🏢 Contexto do Negócio

Empresas que lidam com grande volume de NFes enfrentam desafios como:

- Leitura manual de XML para conferência fiscal
- Dificuldade de consolidar tributos por item
- Falta de base estruturada para análise em BI
- Risco de inconsistências na apuração
- Dependência excessiva de ERP para extração de relatórios

O XML da NFe foi criado para transmissão fiscal, não para análise estratégica.

Este projeto resolve essa lacuna ao estruturar dados fiscais no nível de item, organizando ICMS, PIS e COFINS de forma analítica.

---

## 🛠 Tecnologias e Conceitos Aplicados

- Python 3
- Programação Orientada a Objetos
- Dataclasses
- Manipulação de XML com ElementTree (namespace oficial NFe)
- Estruturação de Pipeline ETL (Extract, Transform, Load)
- Organização modular em camadas
- Interface interativa com Streamlit

---

## 🧠 Estrutura Técnica

O pipeline foi desenvolvido com separação clara de responsabilidades:

### 🔹 Extract

- Leitura do XML da NFe
- Extração de:
  - Dados da nota
  - Emitente e destinatário
  - Totais fiscais
  - Itens detalhados
  - ICMS
  - PIS
  - COFINS

Tratamento seguro para campos inexistentes e padronização de CPF/CNPJ.

---

### 🔹 Transform

- Conversão da estrutura da NFe para formato tabular
- 1 linha por item da nota
- Organização das bases e alíquotas tributárias
- Estrutura pronta para BI ou banco de dados

Permite análises como:

- ICMS por UF
- PIS/COFINS por NCM
- Consolidação por CFOP
- Auditoria de CST
- Comparação entre base e valor apurado

---

### 🔹 Load

- Exportação estruturada em CSV
- Encoding UTF-8
- Compatível com Power BI, Excel ou banco de dados

---

## 💻 Interface Desenvolvida

O projeto inclui uma interface em Streamlit para:

- Upload de múltiplos XML
- Processamento automático
- Download do CSV consolidado

Permite uso por profissionais da área fiscal sem necessidade de conhecimento técnico em Python.

---

## 📈 Resultados e Impacto

- Estruturação automatizada de dados fiscais
- Redução de leitura manual de XML
- Base pronta para análise tributária
- Maior confiabilidade na consolidação de tributos
- Preparação para integração com banco de dados ou Data Warehouse

---

## 💡 Diferencial do Projeto

Este projeto combina:

- Engenharia de dados aplicada
- Conhecimento de estrutura XML da NFe
- Organização técnica em camadas
- Domínio de regra de negócio fiscal
- Preparação de dados para BI

Não se trata apenas de ler XML, mas de transformar informação fiscal complexa em base analítica estruturada.

---

## 👤 Autor

**Rogério Belo de Abreu**  
Analista de Negócios | Dados | Fiscal  
SQL | Power BI | Python | Automação | Modelagem Analítica
