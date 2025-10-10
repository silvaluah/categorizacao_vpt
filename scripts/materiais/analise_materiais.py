#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Script para identificação de materiais específicos em documentos de texto.
"""

# =============================================================================
# 1. IMPORTAÇÕES
# =============================================================================
import pandas as pd
import re
import unicodedata
import os
import argparse

print("Bibliotecas para análise de materiais carregadas com sucesso!")

# =============================================================================
# 2. DICIONÁRIO DE MATERIAIS
# =============================================================================
DICIONARIO_MATERIAIS = [
    # --- POLÍMEROS E PLÁSTICOS ---
    {
        'categoria': 'Polímeros e Plásticos', 'termo_consolidado': 'Rubber (Borracha)',
        'variacoes_termos_busca': 'rubber OR elastomeric material OR synthetic rubber'
    },
    {
        'categoria': 'Polímeros e Plásticos', 'termo_consolidado': 'Plastic (Plástico)',
        'variacoes_termos_busca': 'plastic'
    },
    {
        'categoria': 'Polímeros e Plásticos', 'termo_consolidado': 'Polymer / Polymeric / Elastomer',
        'variacoes_termos_busca': 'polymer* OR polymeric material OR elastomer*'
    },
    {
        'categoria': 'Polímeros e Plásticos', 'termo_consolidado': 'EVA (Ethylene-vinyl acetate)',
        'variacoes_termos_busca': 'eva OR ethylene-vinyl acetate'
    },
    {
        'categoria': 'Polímeros e Plásticos', 'termo_consolidado': 'PVC (Polyvinyl chloride)',
        'variacoes_termos_busca': 'pvc OR polyvinyl chloride OR polyvinyl'
    },
    {
        'categoria': 'Polímeros e Plásticos', 'termo_consolidado': 'Polyurethane / TPU',
        'variacoes_termos_busca': 'polyurethane OR tpu OR thermoplastic polyurethane'
    },
    {
        'categoria': 'Polímeros e Plásticos', 'termo_consolidado': 'Resin (Resina)',
        'variacoes_termos_busca': 'resin*'
    },
    {
        'categoria': 'Polímeros e Plásticos', 'termo_consolidado': 'Latex / Neoprene / Silicone',
        'variacoes_termos_busca': 'latex OR neoprene OR silicone'
    },
    {
        'categoria': 'Polímeros e Plásticos', 'termo_consolidado': 'Nylon / Polyamide',
        'variacoes_termos_busca': 'nylon OR polyamide*'
    },
    {
        'categoria': 'Polímeros e Plásticos', 'termo_consolidado': 'Polyester / Polyesters',
        'variacoes_termos_busca': 'polyester*'
    },
    {
        'categoria': 'Polímeros e Plásticos', 'termo_consolidado': 'Acrylic / Polyacryl',
        'variacoes_termos_busca': 'acrylic* OR polyacryl'
    },
    {
        'categoria': 'Polímeros e Plásticos', 'termo_consolidado': 'Polyolefin / POE',
        'variacoes_termos_busca': 'polyolefin*'
    },
    {
        'categoria': 'Polímeros e Plásticos', 'termo_consolidado': 'Polylactic Acid (PLA)',
        'variacoes_termos_busca': 'polylactic acid OR pla'
    },
    {
        'categoria': 'Polímeros e Plásticos', 'termo_consolidado': 'Thermoplastic / TPE',
        'variacoes_termos_busca': 'thermoplastic OR tpe OR thermoplastic elastomer*'
    },

    # --- MATERIAIS DE ORIGEM NATURAL - VEGETAL ---
    {
        'categoria': 'Origem Natural - Vegetal', 'termo_consolidado': 'Bamboo',
        'variacoes_termos_busca': 'bamboo'
    },
    {
        'categoria': 'Origem Natural - Vegetal', 'termo_consolidado': 'Charcoal (Carvão)',
        'variacoes_termos_busca': 'charcoal'
    },
    {
        'categoria': 'Origem Natural - Vegetal', 'termo_consolidado': 'Wood', 'variacoes_termos_busca': 'wood OR wooden'
    },
    {
        'categoria': 'Origem Natural - Vegetal', 'termo_consolidado': 'Cork', 'variacoes_termos_busca': 'cork'
    },
    {
        'categoria': 'Origem Natural - Vegetal', 'termo_consolidado': 'Straw', 'variacoes_termos_busca': 'straw'
    },
    {
        'categoria': 'Origem Natural - Vegetal', 'termo_consolidado': 'Cotton', 'variacoes_termos_busca': 'cotton'
    },
    {
        'categoria': 'Origem Natural - Vegetal', 'termo_consolidado': 'Plant Fibers (Fibras Vegetais)',
        'variacoes_termos_busca': 'plant fiber* OR linen OR hemp OR palm leaves OR sisal OR natural fiber* OR vegetable filler*'
    },
    {
        'categoria': 'Origem Natural - Vegetal', 'termo_consolidado': 'Paper / Cardboard (Papel / Papelão)',
        'variacoes_termos_busca': 'paper OR cardboard'
    },
    {
        'categoria': 'Origem Natural - Vegetal', 'termo_consolidado': 'Grains / Seeds (Grãos / Sementes)',
        'variacoes_termos_busca': 'grain* OR pips OR seed* OR cherry stone*'
    },
    {
        'categoria': 'Origem Natural - Vegetal', 'termo_consolidado': 'Loofah / Vegetable Sponge',
        'variacoes_termos_busca': 'loofah OR vegetable sponge'
    },

    # --- MATERIAIS DE ORIGEM NATURAL - ANIMAL ---
    {
        'categoria': 'Origem Natural - Animal', 'termo_consolidado': 'Leather (Couro)', 'variacoes_termos_busca': 'leather OR leather fiber*'
    },
    {
        'categoria': 'Origem Natural - Animal', 'termo_consolidado': 'Wool (Lã)', 'variacoes_termos_busca': 'wool'
    },
    {
        'categoria': 'Origem Natural - Animal', 'termo_consolidado': 'Silk (Seda)', 'variacoes_termos_busca': 'silk'
    },

    # --- MINERAIS, METAIS E COMPÓSITOS ---
    {
        'categoria': 'Minerais e Cerâmicas', 'termo_consolidado': 'Ceramics / Graphene / Carbon / Tourmaline',
        'variacoes_termos_busca': 'ceramic* OR graphene OR carbon* OR tourmaline'
    },
    {
        'categoria': 'Minerais e Cerâmicas', 'termo_consolidado': 'Stones (Pedras)', 'variacoes_termos_busca': 'stone*'
    },
    {
        'categoria': 'Metais', 'termo_consolidado': 'Magnet / Metal / Steel / Copper',
        'variacoes_termos_busca': 'magnet* OR metal* OR steel OR copper' # ATUALIZADO
    },

    # --- ADITIVOS E INGREDIENTES ---
    { # NOVO
        'categoria': 'Aditivos e Ingredientes', 'termo_consolidado': 'Aditivos Naturais (Sabão)',
        'variacoes_termos_busca': 'glycerin OR castor oil OR honey OR vitamin e OR turmeric OR sandalwood'
    },

    # --- OUTROS MATERIAIS E COMPONENTES ---
    {
        'categoria': 'Componentes Gerais', 'termo_consolidado': 'Fiber / Fibre / Yarn / Strand',
        'variacoes_termos_busca': 'fiber OR fibre OR yarn* OR strand* OR monofilament OR fusible yarn'
    },
    {
        'categoria': 'Componentes Gerais', 'termo_consolidado': 'Foam / Sponge (Espuma)',
        'variacoes_termos_busca': 'foam* OR sponge'
    },
    {
        'categoria': 'Componentes Gerais', 'termo_consolidado': 'Gel', 'variacoes_termos_busca': 'gel'
    },
    {
        'categoria': 'Componentes Gerais', 'termo_consolidado': 'Adhesive / Glue (Adesivo)',
        'variacoes_termos_busca': 'adhesive* OR glue'
    },
    {
        'categoria': 'Componentes Gerais', 'termo_consolidado': 'Textile / Fabric / Knit / Layer (Têxtil)',
        'variacoes_termos_busca': 'textile* OR fabric OR knit* OR non-woven OR nonwoven OR base layer OR liner OR felt' # ATUALIZADO
    },
    {
        'categoria': 'Componentes Gerais', 'termo_consolidado': 'Spring (Mola)', 'variacoes_termos_busca': 'springs'
    },
    {
        'categoria': 'Componentes Gerais', 'termo_consolidado': 'Pigment / Dye / Ink (Pigmento / Tinta)',
        'variacoes_termos_busca': 'pigment* OR dye OR ink' # ATUALIZADO
    }
]

# =============================================================================
# 3. FUNÇÕES AUXILIARES
# =============================================================================

def normalizar_texto(texto):
    if not isinstance(texto, str): return "" 
    texto = texto.lower()
    texto = unicodedata.normalize('NFKD', texto).encode('ascii', 'ignore').decode('utf-8')
    return texto.strip()

def buscar_materiais(texto_documento, df_materiais):
    materiais_encontrados = []
    texto_documento_normalizado = normalizar_texto(texto_documento)

    for index, row in df_materiais.iterrows():
        termo_consolidado = row['termo_consolidado']
        categoria = row['categoria']
        sugestao_busca = str(row['variacoes_termos_busca'])

        sugestao_busca_normalizada = normalizar_texto(sugestao_busca)
        partes_da_busca = sugestao_busca_normalizada.split(' or ')
        
        regex_parts = []
        for parte in partes_da_busca:
            parte = parte.strip()
            if not parte: continue
            
            parte_escapada = re.escape(parte)
            parte_com_curinga = parte_escapada.replace('\\*', '\\w*')
            regex_parts.append(parte_com_curinga)

        if not regex_parts: continue
        
        search_pattern = r'\b(' + '|'.join(regex_parts) + r')\b'
        
        try:
            matches = re.finditer(search_pattern, texto_documento_normalizado)
            
            matches_unicos = set()
            for match in matches:
                termo_exato = match.group(0)
                if termo_exato not in matches_unicos:
                    # Retorna o termo consolidado e a categoria
                    materiais_encontrados.append((termo_consolidado, categoria))
                    matches_unicos.add(termo_exato)
                    # Break para contar apenas uma vez por conceito
                    break 

        except re.error as e:
            print(f"AVISO: Erro na regex para '{termo_consolidado}': {e}")

    return materiais_encontrados

# =============================================================================
# 4. FUNÇÃO PRINCIPAL
# =============================================================================

def main():
    """Função principal que orquestra a análise de materiais com configurações fixas."""

    # --- CONFIGURAÇÕES FIXAS ---
    # Altere estas variáveis para processar arquivos diferentes
    arquivo_de_entrada_relativo = "input/dataset_chinelo.csv"
    prefixo_de_saida = "chinelo"
    nome_coluna_id = "Código UT"
    nome_coluna_texto = "Título---Resumo"
    # ---------------------------

    # --- Construção de Caminhos ---
    caminho_do_script = os.path.dirname(os.path.abspath(__file__))
    diretorio_raiz = os.path.dirname(os.path.dirname(caminho_do_script))

    caminho_input = os.path.join(diretorio_raiz, arquivo_de_entrada_relativo)
    diretorio_output = os.path.join(diretorio_raiz, 'output', 'materiais') # Salva na subpasta
    arquivo_output = os.path.join(diretorio_output, f"{prefixo_de_saida}_materiais_encontrados.csv")

    col_id_padronizada = normalizar_texto(nome_coluna_id)
    col_texto_padronizada = normalizar_texto(nome_coluna_texto)

    print(f"Iniciando análise de materiais para o arquivo: {caminho_input}")
    
    os.makedirs(diretorio_output, exist_ok=True)
    
    # --- Carregar Dados ---
    df_materiais = pd.DataFrame(DICIONARIO_MATERIAIS)
    try:
        df_documentos = pd.read_csv(caminho_input)
    except FileNotFoundError:
        print(f"ERRO: Arquivo de entrada '{caminho_input}' não encontrado.")
        return
        
    df_documentos.columns = [normalizar_texto(col) for col in df_documentos.columns]

    # --- Processamento ---
    resultados = []
    for index, row in df_documentos.iterrows():
        doc_id = row[col_id_padronizada]
        texto = row[col_texto_padronizada]
        
        materiais_encontrados = buscar_materiais(texto, df_materiais)
        
        conceitos_unicos = {f'"{conceito}" ({categoria})' for conceito, categoria in materiais_encontrados}
        materiais_str = ", ".join(sorted(list(conceitos_unicos))) if conceitos_unicos else "Nenhum material encontrado."
        
        resultados.append({
            col_id_padronizada: doc_id,
            'Materiais_Encontrados': materiais_str,
            'Qtd_Materiais': len(conceitos_unicos)
        })
        print(f"Processado '{doc_id}': {len(conceitos_unicos)} materiais encontrados.")

    df_resultados = pd.DataFrame(resultados)
    df_final = pd.merge(df_documentos, df_resultados, on=col_id_padronizada, how='left')
    
    df_final.to_csv(arquivo_output, index=False)
    print(f"\nAnálise de materiais concluída. Resultados salvos em: {arquivo_output}")
    print("\nAmostra dos resultados:")
    print(df_final.head())

if __name__ == "__main__":
    main()