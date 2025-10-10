import pandas as pd
import argparse
import os
import re

def extrair_conceitos_com_categoria(texto_termos):
    """
    Extrai pares únicos de (conceito, categoria) de uma string.
    Exemplo: '"conceito1" (Categoria A), "conceito2" (Categoria B)' 
             -> {('"conceito1"', '(Categoria A)'), ('"conceito2"', '(Categoria B)')}
    """
    if pd.isna(texto_termos) or "Nenhum termo" in texto_termos:
        return set()
    
    # Usa regex para encontrar pares de "conceito" (categoria)
    # Padrão: ("qualquer coisa entre aspas") seguido por espaços e (qualquer coisa entre parênteses)
    pares_encontrados = re.findall(r'(".*?")\s*(\(.*?\))', texto_termos)
    
    # O resultado de findall será uma lista de tuplas, ex: [('"conceito1"', '(Categoria A)')]
    return set(pares_encontrados)

def criar_matriz(input_csv, output_csv, col_id, col_termos):
    """
    Converte um arquivo CSV de resultados para um formato de matriz binária
    com colunas no formato 'Conceito (Categoria)'.
    """
    try:
        df = pd.read_csv(input_csv)
        print(f"Arquivo '{input_csv}' lido com sucesso. {len(df)} linhas encontradas.")
    except FileNotFoundError:
        print(f"ERRO: Arquivo de entrada '{input_csv}' não foi encontrado.")
        return

    # 1. Adicionar uma nova coluna ao DataFrame com os pares (conceito, categoria)
    df['pares_conceito_categoria'] = df[col_termos].apply(extrair_conceitos_com_categoria)

    # 2. Encontrar todos os nomes de coluna únicos (conceito + categoria)
    todos_os_nomes_de_coluna = set()
    for conjunto_de_pares in df['pares_conceito_categoria']:
        for conceito, categoria in conjunto_de_pares:
            # Junta o conceito e a categoria para formar o nome da coluna
            nome_coluna = f"{conceito} {categoria}"
            todos_os_nomes_de_coluna.add(nome_coluna)
    
    lista_colunas_ordenadas = sorted(list(todos_os_nomes_de_coluna))
    
    if not lista_colunas_ordenadas:
        print("Nenhum conceito encontrado. O arquivo de matriz não será gerado.")
        return
        
    print(f"{len(lista_colunas_ordenadas)} colunas únicas de conceito/categoria serão criadas.")

    # 3. Construir os dados para a nova matriz
    dados_matriz = []
    for index, row in df.iterrows():
        linha_dados = {col_id: row[col_id]}
        
        # Cria um conjunto de nomes de coluna para a linha atual para busca rápida
        nomes_coluna_nesta_linha = {f"{conceito} {categoria}" for conceito, categoria in row['pares_conceito_categoria']}
        
        for nome_coluna in lista_colunas_ordenadas:
            linha_dados[nome_coluna] = 1 if nome_coluna in nomes_coluna_nesta_linha else 0
        
        dados_matriz.append(linha_dados)
            
    # 4. Criar o DataFrame final da matriz e salvar
    df_matriz = pd.DataFrame(dados_matriz)
    
    # Garante que a coluna de ID seja a primeira
    colunas_finais_ordenadas = [col_id] + lista_colunas_ordenadas
    df_matriz = df_matriz[colunas_finais_ordenadas]
    
    df_matriz.to_csv(output_csv, index=False)
    
    print(f"\nConversão para matriz concluída! Arquivo salvo em: {output_csv}")
    print("\nAmostra da matriz gerada:")
    print(df_matriz.head())

def main():
    parser = argparse.ArgumentParser(description="Cria uma matriz binária (Código UT vs. Conceitos) com categorias nos cabeçalhos.")
    parser.add_argument("input_file", type=str, help="Caminho para o arquivo CSV de resultados (ex: output/chinelo_resultados_analise_ia.csv).")
    parser.add_argument("output_file", type=str, help="Caminho para o arquivo de matriz de saída (ex: output/matriz_chinelo.csv).")
    
    args = parser.parse_args()

    COLUNA_ID = 'codigo ut'
    COLUNA_TERMOS = 'Termos_IA_Encontrados'

    caminho_do_script = os.path.dirname(os.path.abspath(__file__))
    diretorio_raiz = os.path.dirname(caminho_do_script)
    
    caminho_input_completo = os.path.join(diretorio_raiz, args.input_file)
    caminho_output_completo = os.path.join(diretorio_raiz, args.output_file)

    criar_matriz(caminho_input_completo, caminho_output_completo, COLUNA_ID, COLUNA_TERMOS)

if __name__ == "__main__":
    main()