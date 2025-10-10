import pandas as pd
import os
import re

def extrair_conceitos(texto_termos):
    """Extrai os pares de ("conceito", (categoria)) de uma string de resultados."""
    if pd.isna(texto_termos) or "Nenhum material" in texto_termos:
        return set()
    return set(re.findall(r'(".*?")\s*(\(.*?\))', texto_termos))

def criar_matriz(input_csv, output_csv, col_id, col_termos):
    """
    Converte um arquivo CSV de resultados de materiais para um formato de matriz binária
    com colunas no formato '"Conceito" (Categoria)'.
    """
    try:
        df = pd.read_csv(input_csv)
        print(f"Arquivo '{input_csv}' lido com sucesso. {len(df)} linhas encontradas.")
    except FileNotFoundError:
        print(f"ERRO: Arquivo de entrada '{input_csv}' não foi encontrado.")
        return

    df['pares_conceito_categoria'] = df[col_termos].apply(extrair_conceitos)

    todos_os_nomes_de_coluna = set()
    for conjunto_de_pares in df['pares_conceito_categoria']:
        for conceito, categoria in conjunto_de_pares:
            nome_coluna = f"{conceito.strip()} {categoria.strip()}"
            todos_os_nomes_de_coluna.add(nome_coluna)
    
    lista_colunas_ordenadas = sorted(list(todos_os_nomes_de_coluna))
    
    if not lista_colunas_ordenadas:
        print("Nenhum conceito encontrado. A matriz não será gerada.")
        return
        
    print(f"{len(lista_colunas_ordenadas)} colunas únicas de material/categoria serão criadas.")

    dados_matriz = []
    for index, row in df.iterrows():
        linha_dados = {col_id: row[col_id]}
        nomes_coluna_nesta_linha = {f"{conceito.strip()} {categoria.strip()}" for conceito, categoria in row['pares_conceito_categoria']}
        
        for nome_coluna in lista_colunas_ordenadas:
            linha_dados[nome_coluna] = 1 if nome_coluna in nomes_coluna_nesta_linha else 0
        
        dados_matriz.append(linha_dados)
            
    df_matriz = pd.DataFrame(dados_matriz)
    
    colunas_finais_ordenadas = [col_id] + lista_colunas_ordenadas
    df_matriz = df_matriz[colunas_finais_ordenadas]
    
    df_matriz.to_csv(output_csv, index=False)
    
    print(f"\nConversão para matriz concluída! Arquivo salvo em: {output_csv}")
    print("\nAmostra da matriz de materiais gerada:")
    print(df_matriz.head())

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
    caminho_output = os.path.join(diretorio_raiz, 'output', 'materiais', f'matriz_materiais_{PREFIXO}.csv')
    
    os.makedirs(os.path.dirname(caminho_output), exist_ok=True)

    print(f"Iniciando conversão de matriz para o prefixo: '{PREFIXO}'")
    
    criar_matriz(caminho_input, caminho_output, COLUNA_ID, COLUNA_TERMOS)

if __name__ == "__main__":
    main()