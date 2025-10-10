import pandas as pd
import argparse
import os
import re
from collections import defaultdict

def extrair_conceitos_hierarquicos(texto_termos):
    """
    Extrai os nomes completos dos conceitos de uma string.
    Exemplo: '"Conceito A" (Categoria 1), "Conceito B" (Categoria 2)'
             -> ['"Conceito A" (Categoria 1)', '"Conceito B" (Categoria 2)']
    """
    if pd.isna(texto_termos) or "Nenhum termo" in texto_termos:
        return []
    
    # Encontra cada par de "conceito" (categoria) como uma unidade
    return re.findall(r'(".*?"\s*\(.*?\))', texto_termos)

def criar_grupos_vpt(input_csv, output_txt, col_id, col_termos):
    """
    Cria um arquivo de agrupamento para VantagePoint, listando Documentos por Conceito.
    """
    try:
        df = pd.read_csv(input_csv)
        print(f"Arquivo '{input_csv}' lido com sucesso. {len(df)} linhas encontradas.")
    except FileNotFoundError:
        print(f"ERRO: Arquivo de entrada '{input_csv}' não foi encontrado.")
        return

    # 1. Inverter os dados: criar um dicionário de {Conceito: [Lista de Codigo_UT]}
    grupos_de_conceitos = defaultdict(list)

    for index, row in df.iterrows():
        codigo_ut = row[col_id]
        conceitos_nesta_linha = extrair_conceitos_hierarquicos(row[col_termos])
        
        for conceito in conceitos_nesta_linha:
            # Limpa o nome do conceito para usar como chave
            # Ex: '"bamboo..." (Materiais Ecológicos)' -> 'bamboo... (Materiais Ecológicos)'
            nome_grupo = conceito.replace('"', '').strip()
            grupos_de_conceitos[nome_grupo].append(codigo_ut)
            
    if not grupos_de_conceitos:
        print("Nenhum conceito encontrado para agrupar. O arquivo de saída não será gerado.")
        return
        
    print(f"{len(grupos_de_conceitos)} grupos de conceitos serão criados.")

    # 2. Escrever o dicionário invertido no formato de lista do VantagePoint
    with open(output_txt, 'w', encoding='utf-8') as f:
        f.write("# Arquivo de Agrupamento para VantagePoint (Documentos por Conceito)\n\n")
        
        # Ordena os grupos alfabeticamente para um arquivo consistente
        for nome_grupo in sorted(grupos_de_conceitos.keys()):
            # Escreve o nome do grupo (termo preferencial)
            f.write(nome_grupo + "\n")
            
            # Escreve cada Código UT associado a esse grupo
            lista_codigos = sorted(grupos_de_conceitos[nome_grupo])
            for codigo_ut in lista_codigos:
                linha_formatada = f"0 1 ^{codigo_ut}$"
                f.write(linha_formatada + "\n")
            
            f.write("\n") # Adiciona uma linha em branco para legibilidade
            
    print(f"Arquivo de grupos VantagePoint salvo com sucesso em: {output_txt}")


def main():
    parser = argparse.ArgumentParser(description="Cria um arquivo de agrupamento para VantagePoint a partir de um arquivo de resultados.")
    parser.add_argument("input_file", type=str, help="Caminho para o arquivo CSV de resultados (ex: output/chinelo_resultados_analise_ia.csv).")
    parser.add_argument("output_file", type=str, help="Caminho para o arquivo de agrupamento de saída (ex: output/grupos_vpt.txt).")
    
    args = parser.parse_args()

    COLUNA_ID = 'codigo ut'
    COLUNA_TERMOS = 'Termos_IA_Encontrados'

    caminho_do_script = os.path.dirname(os.path.abspath(__file__))
    diretorio_raiz = os.path.dirname(caminho_do_script)
    
    caminho_input_completo = os.path.join(diretorio_raiz, args.input_file)
    caminho_output_completo = os.path.join(diretorio_raiz, args.output_file)

    criar_grupos_vpt(caminho_input_completo, caminho_output_completo, COLUNA_ID, COLUNA_TERMOS)

if __name__ == "__main__":
    main()