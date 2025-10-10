import pandas as pd
import os
import re
from collections import defaultdict

def extrair_conceitos_hierarquicos(texto_termos):
    """Extrai os nomes completos dos conceitos de uma string de resultados."""
    if pd.isna(texto_termos) or "Nenhum material" in texto_termos:
        return []
    return re.findall(r'(".*?"\s*\(.*?\))', texto_termos)

def criar_grupos_vpt(input_csv, output_txt, col_id, col_termos):
    """
    Cria um arquivo de agrupamento para VantagePoint, listando Documentos por Material.
    """
    try:
        df = pd.read_csv(input_csv)
        print(f"Arquivo '{input_csv}' lido com sucesso. {len(df)} linhas encontradas.")
    except FileNotFoundError:
        print(f"ERRO: Arquivo de entrada '{input_csv}' não foi encontrado.")
        return

    grupos_de_conceitos = defaultdict(list)

    for index, row in df.iterrows():
        codigo_ut = row[col_id]
        conceitos_nesta_linha = extrair_conceitos_hierarquicos(row[col_termos])
        
        for conceito in conceitos_nesta_linha:
            nome_grupo = conceito.replace('"', '').strip()
            grupos_de_conceitos[nome_grupo].append(codigo_ut)
            
    if not grupos_de_conceitos:
        print("Nenhum conceito encontrado para agrupar. O arquivo de saída não será gerado.")
        return
        
    print(f"{len(grupos_de_conceitos)} grupos de materiais serão criados.")

    with open(output_txt, 'w', encoding='utf-8') as f:
        f.write("# Arquivo de Agrupamento de Materiais para VantagePoint\n\n")
        
        for nome_grupo in sorted(grupos_de_conceitos.keys()):
            f.write(nome_grupo + "\n")
            
            lista_codigos = sorted(grupos_de_conceitos[nome_grupo])
            for codigo_ut in lista_codigos:
                linha_formatada = f"0 1 ^{codigo_ut}$"
                f.write(linha_formatada + "\n")
            
            f.write("\n")
            
    print(f"Arquivo de grupos de materiais salvo com sucesso em: {output_txt}")


def main():
    """Função principal com configurações fixas."""

    # --- CONFIGURAÇÕES FIXAS ---
    # Altere o prefixo para mudar os arquivos de entrada e saída
    PREFIXO = "chinelo"

    COLUNA_ID = 'codigo ut'
    COLUNA_TERMOS = 'Materiais_Encontrados'
    # ---------------------------
    
    # --- Construção de Caminhos ---
    caminho_do_script = os.path.dirname(os.path.abspath(__file__))
    diretorio_raiz = os.path.dirname(os.path.dirname(caminho_do_script))
    
    caminho_input = os.path.join(diretorio_raiz, 'output', 'materiais', f'{PREFIXO}_materiais_encontrados.csv')
    caminho_output = os.path.join(diretorio_raiz, 'output', 'tesauros', f'grupos_por_material_{PREFIXO}.txt')

    os.makedirs(os.path.dirname(caminho_output), exist_ok=True)

    print(f"Iniciando criação de grupos para o prefixo: '{PREFIXO}'")

    criar_grupos_vpt(caminho_input, caminho_output, COLUNA_ID, COLUNA_TERMOS)

if __name__ == "__main__":
    main()