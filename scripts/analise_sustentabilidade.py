#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Script para análise de sustentabilidade em documentos de texto.
Este script é configurável via linha de comando para processar diferentes arquivos CSV.
"""

# =============================================================================
# 1. IMPORTAÇÕES
# =============================================================================
import pandas as pd
import re
from collections import Counter
import unicodedata
import os
import argparse

print("Bibliotecas carregadas com sucesso!")

# =============================================================================
# 2. DICIONÁRIO DE TERMOS DE SUSTENTABILIDADE
# =============================================================================
DADOS_TERMOS_IA_LISTA = [
    # --- MATERIAIS ECOLÓGICOS ---
    {
        'foco_principal': 'Sustentabilidade', 'categoria_ia': 'Materiais Ecológicos',
        'termos_consolidados': 'natural material, natural plants',
        'variacoes_termos_busca': 'natural material* OR natural plant*',
        'peso_do_termo': 3,
        'descricao_termo': 'Refere-se a materiais de origem vegetal ou animal com menor processamento.'
    },
    {
        'foco_principal': 'Sustentabilidade', 'categoria_ia': 'Materiais Ecológicos',
        'termos_consolidados': 'bamboo, wood, paper, coffee, cork, straw',
        'variacoes_termos_busca': 'bamboo OR wood OR paper OR coffee OR cork OR straw',
        'peso_do_termo': 3,
        'descricao_termo': 'Materiais específicos de origem natural, renovável e/ou reciclada.'
    },
    {
        'foco_principal': 'Sustentabilidade', 'categoria_ia': 'Materiais Ecológicos',
        'termos_consolidados': 'natural rubber',
        'variacoes_termos_busca': 'natural rubber',
        'peso_do_termo': 4,
        'descricao_termo': 'Borracha extraída de fontes vegetais, alternativa à borracha sintética.'
    },
    {
        'foco_principal': 'Sustentabilidade', 'categoria_ia': 'Materiais Ecológicos',
        'termos_consolidados': 'degradable, biodegradable, decomposable',
        'variacoes_termos_busca': 'biodegrad* OR degrad* OR descompos*',
        'peso_do_termo': 5,
        'descricao_termo': 'Materiais que se decompõem por ação de microrganismos ou processos naturais.'
    },
    {
        'foco_principal': 'Sustentabilidade', 'categoria_ia': 'Materiais Ecológicos',
        'termos_consolidados': 'plant-based, bio-based, bio-derived',
        'variacoes_termos_busca': 'plant-based OR plantbased OR bio-based OR biobased OR bio-deriv*',
        'peso_do_termo': 5,
        'descricao_termo': 'Indica que o material tem origem em plantas ou outras fontes biológicas renováveis.'
    },
    {
        'foco_principal': 'Sustentabilidade', 'categoria_ia': 'Materiais Ecológicos',
        'termos_consolidados': 'compostable',
        'variacoes_termos_busca': 'compost*',
        'peso_do_termo': 5,
        'descricao_termo': 'Materiais que se decompõem em condições de compostagem, transformando-se em adubo.'
    },

    # --- CICLO DE VIDA E GESTÃO DE RESÍDUOS ---
    {
        'foco_principal': 'Sustentabilidade', 'categoria_ia': 'Ciclo de Vida e Gestão de Resíduos',
        'termos_consolidados': 'recycle, recycled, recycling, recyclable, recyclability',
        'variacoes_termos_busca': 'recycl*',
        'peso_do_termo': 5,
        'descricao_termo': 'Processo de conversão de resíduos em novos materiais ou produtos.'
    },
    {
        'foco_principal': 'Sustentabilidade', 'categoria_ia': 'Ciclo de Vida e Gestão de Resíduos',
        'termos_consolidados': 'reuse, reused, reusable, repeated use',
        'variacoes_termos_busca': 'reuse* OR reusable OR repeated use OR used repeatedly OR used for many times',
        'peso_do_termo': 5,
        'descricao_termo': 'Capacidade de um produto ser utilizado novamente para a mesma ou outra função.'
    },
    {
        'foco_principal': 'Sustentabilidade', 'categoria_ia': 'Ciclo de Vida e Gestão de Resíduos',
        'termos_consolidados': 'disposable',
        'variacoes_termos_busca': 'disposable',
        'peso_do_termo': 1,
        'descricao_termo': 'Refere-se a produtos de uso único, um aspecto chave na gestão de resíduos.'
    },
    {
        'foco_principal': 'Sustentabilidade', 'categoria_ia': 'Ciclo de Vida e Gestão de Resíduos',
        'termos_consolidados': 'waste, scrap, landfill',
        'variacoes_termos_busca': 'waste* OR residual OR scrap* OR landfill*',
        'peso_do_termo': 1,
        'descricao_termo': 'Termos relacionados a resíduos, sobras de produção e aterros sanitários.'
    },

    # --- ENERGIA E EMISSÕES ---
    {
        'foco_principal': 'Sustentabilidade', 'categoria_ia': 'Energia e Emissões',
        'termos_consolidados': 'energy-saving, renewable energy, sustainable energy, solar energy',
        'variacoes_termos_busca': 'energy-saving OR energy saving OR saves energy OR renewable energy OR sustainable energy OR solar energy',
        'peso_do_termo': 4,
        'descricao_termo': 'Termos relacionados ao uso de energia limpa, renovável ou à eficiência energética.'
    },
    {
        'foco_principal': 'Sustentabilidade', 'categoria_ia': 'Energia e Emissões',
        'termos_consolidados': 'low-carbon, carbon footprint',
        'variacoes_termos_busca': 'low-carbon OR low carbon OR carbon footprint',
        'peso_do_termo': 4,
        'descricao_termo': 'Termos relacionados à emissão de carbono e seu impacto.'
    },
    
    # --- EFICIÊNCIA DE RECURSOS ---
    {
        'foco_principal': 'Sustentabilidade', 'categoria_ia': 'Eficiência de Recursos',
        'termos_consolidados': 'economical, cost-effective, cost reduction, inexpensive',
        'variacoes_termos_busca': 'economical OR cost-effective OR cost effective OR cost reduction OR low cost OR inexpensive',
        'peso_do_termo': 2,
        'descricao_termo': 'Refere-se à eficiência no uso de recursos, resultando em menor custo e desperdício.'
    },

    # --- IMPACTO AMBIENTAL, SAÚDE E POLUIÇÃO ---
    {
        'foco_principal': 'Sustentabilidade', 'categoria_ia': 'Impacto Ambiental e Poluição',
        'termos_consolidados': 'sustainability, sustainable',
        'variacoes_termos_busca': 'sustainab*',
        'peso_do_termo': 5,
        'descricao_termo': 'O próprio conceito de sustentabilidade.'
    },
    {
        'foco_principal': 'Sustentabilidade', 'categoria_ia': 'Impacto Ambiental e Poluição',
        'termos_consolidados': 'eco friendly, environmentally friendly, environment-protective, ecological material',
        'variacoes_termos_busca': 'eco friendly OR eco-friendly OR environmentally friendly OR environment-friendly OR environment protective OR ecological material*',
        'peso_do_termo': 4,
        'descricao_termo': 'Expressões que indicam um baixo impacto ou benefício para o meio ambiente.'
    },
    {
        'foco_principal': 'Sustentabilidade', 'categoria_ia': 'Impacto Ambiental e Poluição',
        'termos_consolidados': 'pollution, non-pollutant, reduces emissions, environmental impact',
        'variacoes_termos_busca': 'pollutan* OR pollution* OR emission* OR environmental impact',
        'peso_do_termo': 3,
        'descricao_termo': 'Termos relacionados à poluição, emissões e o impacto ambiental geral.'
    },
    {
        'foco_principal': 'Sustentabilidade', 'categoria_ia': 'Impacto Ambiental e Poluição',
        'termos_consolidados': 'non-toxic, toxicity, health, antibacterial, deodorization',
        'variacoes_termos_busca': 'non-toxic OR nontoxic OR non-toluene OR toxicity OR health* OR anti-bacter* OR antibacterial OR deodor*',
        'peso_do_termo': 4,
        'descricao_termo': 'Refere-se à ausência de toxicidade e a benefícios para a saúde.'
    },

    # --- DESIGN E DURABILIDADE ---
    {
        'foco_principal': 'Sustentabilidade', 'categoria_ia': 'Design e Durabilidade',
        'termos_consolidados': 'durable, durability, prolonged service life, long working life, sustain wear',
        'variacoes_termos_busca': 'durab* OR prolong* life* OR service life* OR long working life OR lengthen* life OR sustain wear',
        'peso_do_termo': 4,
        'descricao_termo': 'Refere-se à capacidade do produto de durar mais tempo.'
    },
    {
        'foco_principal': 'Sustentabilidade', 'categoria_ia': 'Design e Durabilidade',
        'termos_consolidados': 'changeable, interchangeable, detachable, modular, design for disassembly',
        'variacoes_termos_busca': 'changeable* OR interchangeable* OR detachable* OR modular* OR design for disassembly',
        'peso_do_termo': 4,
        'descricao_termo': 'Conceitos de design que permitem a troca de peças, reparo e desmontagem.'
    },
    {
        'foco_principal': 'Sustentabilidade', 'categoria_ia': 'Design e Durabilidade',
        'termos_consolidados': 'wear-resistant, wear-resisting, anti-wear',
        'variacoes_termos_busca': 'wear-resistan* OR wear resistan* OR anti-wear',
        'peso_do_termo': 3,
        'descricao_termo': 'Indica que o produto resiste ao desgaste físico do uso contínuo.'
    },
    {
        'foco_principal': 'Sustentabilidade', 'categoria_ia': 'Design e Durabilidade',
        'termos_consolidados': 'lightweight',
        'variacoes_termos_busca': 'lightweight',
        'peso_do_termo': 2,
        'descricao_termo': 'Pode indicar uso mais eficiente de materiais e menor consumo de energia no transporte.'
    }
]


# =============================================================================
# 3. DEFINIÇÃO DE FUNÇÕES AUXILIARES
# =============================================================================

def _padronizar_nomes_colunas(df):
    """Padroniza os nomes das colunas de um DataFrame."""
    df.columns = (
        df.columns.str.strip()
        .str.normalize('NFKD')
        .str.encode('ascii', errors='ignore')
        .str.decode('utf-8')
        .str.lower()
    )
    return df

def normalizar_texto(texto):
    """Normaliza o texto: minúsculas, remove acentos."""
    if not isinstance(texto, str):
        return "" 
    texto = texto.lower()
    texto = unicodedata.normalize('NFKD', texto).encode('ascii', 'ignore').decode('utf-8')
    return texto.strip()

def carregar_documentos(caminho_csv):
    """Carrega o CSV de documentos e padroniza os nomes das colunas."""
    df_docs = None
    try:
        df_docs = pd.read_csv(caminho_csv)
    except pd.errors.ParserError:
        print(f"AVISO: ParserError ao carregar '{caminho_csv}'. Tentando com ';'.")
        df_docs = pd.read_csv(caminho_csv, sep=';')
    except FileNotFoundError:
        print(f"ERRO: Arquivo de documentos '{caminho_csv}' não encontrado. O script será encerrado.")
        return None
        
    if df_docs is not None:
        df_docs = _padronizar_nomes_colunas(df_docs)
    return df_docs

def buscar_termos_em_documento(texto_documento, df_termos_ia):
    """
    Busca os termos de IA em um único documento, retornando o peso de cada termo.
    """
    termos_encontrados = []
    texto_documento_normalizado = normalizar_texto(texto_documento)

    for index, row in df_termos_ia.iterrows():
        termo_consolidado = row['termos_consolidados']
        categoria = row['categoria_ia']
        sugestao_busca = str(row['sugestao_busca_ia'])

        if not sugestao_busca:
            continue

        sugestao_busca_normalizada = normalizar_texto(sugestao_busca)
        partes_da_busca = sugestao_busca_normalizada.split(' or ')
        
        regex_parts = []
        for parte in partes_da_busca:
            parte = parte.strip()
            if not parte:
                continue
            
            parte_escapada = re.escape(parte)
            parte_com_curinga = parte_escapada.replace('\\*', '\\w*')
            regex_parts.append(parte_com_curinga)

        if not regex_parts:
            continue
        
        search_pattern = r'\b(' + '|'.join(regex_parts) + r')\b'
        
        try:
            matches = re.finditer(search_pattern, texto_documento_normalizado)
            
            matches_unicos = set()
            for match in matches:
                termo_exato = match.group(0)
                if termo_exato not in matches_unicos:
                    peso = row.get('peso_do_termo', 1)
                    termos_encontrados.append((termo_consolidado, categoria, termo_exato, peso))
                    matches_unicos.add(termo_exato)

        except re.error as e:
            print(f"AVISO: Erro na expressão regular para '{termo_consolidado}': {e}")
            print(f"Padrão: {search_pattern}")

    return termos_encontrados

# =============================================================================
# 4. FUNÇÕES DE EXECUÇÃO DAS ETAPAS
# =============================================================================

def etapa_criar_df_termos():
    """Cria e prepara o DataFrame de termos a partir da lista global."""
    print("Criando e processando o DataFrame de termos de IA...")
    df_termos_ia = pd.DataFrame(DADOS_TERMOS_IA_LISTA)
    df_termos_ia = _padronizar_nomes_colunas(df_termos_ia.copy())
    if 'sugestao_busca_ia' not in df_termos_ia.columns:
        df_termos_ia['sugestao_busca_ia'] = df_termos_ia['variacoes_termos_busca']
    df_termos_ia['sugestao_busca_ia'] = df_termos_ia['sugestao_busca_ia'].fillna('').astype(str)
    print(f"DataFrame 'df_termos_ia' criado com {len(df_termos_ia)} termos.")
    return df_termos_ia

def etapa_execucao_principal(df_docs, df_termos, coluna_id, coluna_texto, arquivo_output):
    """Processa todos os documentos e gera o DataFrame de resultados."""
    print("\n--- Iniciando a Execução Principal ---")
    resultados_por_documento = []

    for index, doc_row in df_docs.iterrows():
        doc_id = doc_row[coluna_id] 
        texto = doc_row[coluna_texto] 
        
        encontrados = buscar_termos_em_documento(texto, df_termos)
        
        score_sustentabilidade = 0
        termos_unicos = {}
        
        for termo_consolidado, categoria, match_exato, peso in encontrados:
            if termo_consolidado not in termos_unicos:
                termos_unicos[termo_consolidado] = (categoria, peso)
                
        termos_formatados = []
        for conceito, (categoria, peso) in termos_unicos.items():
            termos_formatados.append(f'"{conceito}" ({categoria})')
            score_sustentabilidade += peso

        termos_str = ", ".join(termos_formatados) if termos_formatados else "Nenhum termo de IA encontrado."

        resultados_por_documento.append({
            coluna_id: doc_id, 
            'Termos_IA_Encontrados': termos_str,
            'Qtd_Conceitos_IA': len(termos_unicos),
            'Score_Sustentabilidade': score_sustentabilidade
        })
        print(f"Processado '{doc_id}': {len(termos_unicos)} conceitos encontrados. Score: {score_sustentabilidade}")

    df_resultados = pd.DataFrame(resultados_por_documento)
    df_final = pd.merge(df_docs, df_resultados, on=coluna_id, how='left')

    df_final.to_csv(arquivo_output, index=False)
    print(f"\nAnálise concluída. Resultados salvos em: {arquivo_output}")
    print("Primeiras linhas do DataFrame final:")
    print(df_final.head())
    
    return df_final

def etapa_analise_finais(df_final, coluna_id, coluna_texto, arquivo_output):
    """Analisa os resultados finais e gera o arquivo de documentos não encontrados."""
    print("\n--- Analisando Documentos Sem Termos Encontrados ---")
    if df_final is not None:
        docs_sem_termos = df_final[df_final['Qtd_Conceitos_IA'] == 0]

        if not docs_sem_termos.empty:
            print(f"Total de {len(docs_sem_termos)} documentos sem termos de IA encontrados.")
            
            colunas_para_exibir = [coluna_id, coluna_texto, 'Termos_IA_Encontrados', 'Qtd_Conceitos_IA']
            print("Amostra dos documentos sem termos:")
            print(docs_sem_termos.get(colunas_para_exibir, "Erro ao selecionar colunas.").head())
            
            docs_sem_termos.to_csv(arquivo_output, index=False)
            print(f"\nLista de documentos sem termos salva em: '{arquivo_output}'.")
        else:
            print("Parabéns! Todos os documentos tiveram pelo menos um termo de IA encontrado.")
    else:
        print("DataFrame 'df_final' não foi gerado. Etapa pulada.")
    print("--- Fim da Análise Final ---")

# =============================================================================
# 5. BLOCO DE EXECUÇÃO PRINCIPAL
# =============================================================================

def main():
    """Função principal que orquestra a execução do script."""
    
    parser = argparse.ArgumentParser(description="Analisa um arquivo CSV em busca de termos de sustentabilidade.")
    parser.add_argument("input_file", type=str, help="Caminho para o arquivo CSV de entrada (ex: input/amostra.csv).")
    parser.add_argument("output_prefix", type=str, help="Prefixo para os arquivos de saída (ex: 'amostra' ou 'chinelo').")
    parser.add_argument("--col_id", type=str, default="Código UT", help="Nome da coluna de ID no arquivo de entrada.")
    parser.add_argument("--col_texto", type=str, default="Título-Resumo", help="Nome da coluna de texto no arquivo de entrada.")
    
    args = parser.parse_args()

    caminho_do_script = os.path.dirname(os.path.abspath(__file__))
    diretorio_raiz = os.path.dirname(caminho_do_script)

    caminho_input_completo = os.path.join(diretorio_raiz, args.input_file)
    diretorio_output = os.path.join(diretorio_raiz, 'output')
    
    arquivo_output_resultados = os.path.join(diretorio_output, f"{args.output_prefix}_resultados_analise_ia.csv")
    arquivo_output_sem_termos = os.path.join(diretorio_output, f"{args.output_prefix}_documentos_sem_termos_ia.csv")

    coluna_id_padronizada = normalizar_texto(args.col_id)
    coluna_texto_padronizada = normalizar_texto(args.col_texto)

    print(f"Iniciando análise para o arquivo: {caminho_input_completo}")
    print(f"Usando coluna de ID: '{coluna_id_padronizada}' e coluna de texto: '{coluna_texto_padronizada}'")
    
    os.makedirs(diretorio_output, exist_ok=True)
    
    df_termos_ia = etapa_criar_df_termos()
    
    df_documentos = carregar_documentos(caminho_input_completo)
    if df_documentos is None:
        return

    df_final = etapa_execucao_principal(
        df_docs=df_documentos, 
        df_termos=df_termos_ia, 
        coluna_id=coluna_id_padronizada, 
        coluna_texto=coluna_texto_padronizada, 
        arquivo_output=arquivo_output_resultados
    )
    
    etapa_analise_finais(
        df_final=df_final,
        coluna_id=coluna_id_padronizada,
        coluna_texto=coluna_texto_padronizada,
        arquivo_output=arquivo_output_sem_termos
    )
    
    print("\nScript concluído com sucesso!")

if __name__ == "__main__":
    main()