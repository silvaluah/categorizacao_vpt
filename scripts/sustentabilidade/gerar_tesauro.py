import argparse
import os
import importlib.util

def load_dict_from_script(script_path):
    """
    Carrega a variável DADOS_TERMOS_IA_LISTA de um script Python externo.
    """
    try:
        spec = importlib.util.spec_from_file_location("config_module", script_path)
        config_module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(config_module)
        return config_module.DADOS_TERMOS_IA_LISTA
    except Exception as e:
        print(f"ERRO: Não foi possível carregar o dicionário do script '{script_path}'.")
        print(f"Detalhe: {e}")
        return None

def parse_thesaurus(file_path):
    """
    Lê um arquivo .the e o converte para um dicionário Python.
    """
    thesaurus = {}
    current_term = None
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            for line in f:
                stripped_line = line.strip()
                if not stripped_line or stripped_line.startswith('#'):
                    continue
                
                if line.startswith('\t'):
                    if current_term:
                        thesaurus.setdefault(current_term, set()).add(stripped_line)
                else:
                    current_term = stripped_line
                    thesaurus.setdefault(current_term, set())
    except FileNotFoundError:
        print(f"AVISO: Arquivo de tesauro de entrada '{file_path}' não encontrado. Um novo será criado.")
    
    return thesaurus

def write_thesaurus(file_path, thesaurus_data):
    """
    Escreve um dicionário Python no formato de arquivo .the.
    """
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write("# Tesauro de Sustentabilidade Gerado Automaticamente\n\n")
        
        # Ordena os termos preferenciais para um arquivo organizado
        for preferred_term in sorted(thesaurus_data.keys()):
            f.write(preferred_term + "\n")
            
            # Ordena as variações para consistência
            for variation in sorted(list(thesaurus_data[preferred_term])):
                f.write(f"\t{variation}\n")
            f.write("\n") # Adiciona uma linha em branco para legibilidade
            
    print(f"Tesauro salvo com sucesso em: {file_path}")

def main():
    parser = argparse.ArgumentParser(description="Gera ou atualiza um arquivo de tesauro (.the) a partir do dicionário de um script Python.")
    parser.add_argument("output_file", type=str, help="Caminho para o arquivo de tesauro de saída (ex: output/sustentabilidade.the).")
    parser.add_argument("--main_script", type=str, default="scripts/sustentabilidade/analise_sustentabilidade.py", help="Caminho para o script principal que contém o dicionário.")
    parser.add_argument("--input_thesaurus", type=str, help="[Opcional] Caminho para um arquivo .the existente para mesclar/atualizar.")
    
    args = parser.parse_args()

    diretorio_raiz = os.getcwd()
    script_path = os.path.join(diretorio_raiz, args.main_script)
    output_path = os.path.join(diretorio_raiz, args.output_file)

    dicionario_termos = load_dict_from_script(script_path)
    if not dicionario_termos:
        return

    thesaurus_final = {}
    if args.input_thesaurus:
        input_thesaurus_path = os.path.join(diretorio_raiz, args.input_thesaurus)
        thesaurus_final = parse_thesaurus(input_thesaurus_path)

    # --- NOVA LÓGICA HIERÁRQUICA ---
    for item in dicionario_termos:
        # Pega a hierarquia completa
        foco = item.get('foco_principal', 'Sem Foco') # Usa .get() para segurança
        categoria = item.get('categoria_ia', 'Sem Categoria')
        termo = item.get('termos_consolidados', 'Sem Termo')
        
        # Cria o termo preferencial hierárquico
        termo_preferencial_hierarquico = f"{foco}|{categoria}|{termo}"
        
        variacoes_str = item.get('variacoes_termos_busca', '')
        
        thesaurus_final.setdefault(termo_preferencial_hierarquico, set())
        
        variacoes = [v.strip() for v in variacoes_str.split(' OR ')]
        thesaurus_final[termo_preferencial_hierarquico].update(variacoes)
    # --- FIM DA NOVA LÓGICA ---
        
    write_thesaurus(output_path, thesaurus_final)

if __name__ == "__main__":
    main()