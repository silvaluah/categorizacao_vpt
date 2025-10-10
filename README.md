# Análise de Sustentabilidade em Documentos de Patentes de Calçados

##  Visão Geral

Este projeto é uma ferramenta de automação para a análise de conteúdo de documentos, especificamente focada em identificar e quantificar conceitos de sustentabilidade em resumos de patentes do setor de calçados.

Utilizando um dicionário customizado (taxonomia) de termos de sustentabilidade, o script principal processa arquivos CSV, busca por variações de termos, classifica os documentos com base nos conceitos encontrados e atribui um "Score de Sustentabilidade" ponderado. Scripts adicionais permitem o pós-processamento dos dados para formatos de matriz, facilitando análises bibliométricas em softwares como VantagePoint ou outras ferramentas de visualização de dados.

### Principais Funcionalidades

-   **Processamento de CSV:** Lê arquivos de entrada com identificadores de documentos e textos.
-   **Busca Flexível de Termos:** Utiliza expressões regulares para encontrar variações de termos, sinônimos e truncagens (ex: `recycl*`).
-   **Taxonomia Customizável:** A classificação é baseada em um dicionário Python de fácil edição, permitindo a inclusão de novos termos e conceitos.
-   **Score Ponderado:** Atribui um "Score de Sustentabilidade" a cada documento com base no peso dos conceitos encontrados, permitindo uma análise quantitativa da relevância.
-   **Execução via Linha de Comando:** O script é parametrizável, permitindo analisar diferentes arquivos e colunas sem alterar o código.
-   **Geração de Múltiplos Outputs:** Cria um relatório detalhado dos termos encontrados, uma lista de documentos não classificados (para melhoria contínua) e uma matriz binária para análises posteriores.

## Estrutura do Projeto

O projeto está organizado da seguinte forma:

```
/
├── input/
│   ├── amostra_sustentabilidade.csv
│   └── dataset_chinelo.csv
├── notebooks/
│   ├── analise_exploratoria_termos.ipynb
│   └── analise_termos.ipynb
├── output/
│   ├── (arquivos de resultado são gerados aqui)
├── scripts/
│   ├── analise_sustentabilidade.py
│   └── criar_matriz.py
├── .venv/
├── README.md
└── requirements.txt
```

-   **`/input`**: Contém os arquivos de dados brutos em formato `.csv`.
-   **`/notebooks`**: Jupyter Notebooks utilizados para desenvolvimento, testes e análises exploratórias.
-   **`/output`**: Diretório onde todos os arquivos de resultado gerados pelos scripts são salvos.
-   **`/scripts`**: Contém os scripts Python principais para automação.
    -   `analise_sustentabilidade.py`: O script principal que realiza a análise e o scoring.
    -   `criar_matriz.py`: Um script de pós-processamento para converter os resultados em uma matriz binária.
-   **`requirements.txt`**: Lista de todas as dependências Python necessárias para o projeto.
-   **`README.md`**: Este arquivo.

## Instalação e Configuração

Para rodar este projeto, siga os passos abaixo.

**1. Clone o Repositório**

```bash
git clone <url-do-seu-repositorio>
cd <nome-do-repositorio>
```

**2. Crie e Ative um Ambiente Virtual (Recomendado)**

Isso isola as dependências do projeto.

```bash
# Criar o ambiente virtual
python -m venv .venv

# Ativar no Linux/macOS
source .venv/bin/activate

# Ativar no Windows (PowerShell)
# .\.venv\Scripts\Activate.ps1
```

**3. Instale as Dependências**

Com o ambiente virtual ativado, instale as bibliotecas necessárias.

```bash
pip install -r requirements.txt
```

**4. Adicione seus Dados**

Certifique-se de que seus arquivos `.csv` de entrada estão localizados na pasta `/input`.

## Como Usar os Scripts

Todos os comandos devem ser executados a partir do **diretório raiz do projeto**, com o ambiente virtual ativado.

### 1. Análise Principal (`analise_sustentabilidade.py`)

Este script lê um arquivo de entrada, classifica os documentos e gera os arquivos de resultado.

**Sintaxe do Comando:**

```bash
python scripts/analise_sustentabilidade.py <arquivo_de_entrada> <prefixo_de_saida> [--col_id "Nome da Coluna ID"] [--col_texto "Nome da Coluna Texto"]
```

**Exemplos de Uso:**

-   **Para analisar o arquivo `amostra_sustentabilidade.csv`:**

    ```bash
    python scripts/analise_sustentabilidade.py input/amostra_sustentabilidade.csv amostra
    ```    *Isso irá gerar `amostra_resultados_analise_ia.csv` e `amostra_documentos_sem_termos_ia.csv` na pasta `output`.*

-   **Para analisar o arquivo `dataset_chinelo.csv` (com colunas de nome diferente):**

    ```bash
    python scripts/analise_sustentabilidade.py input/dataset_chinelo.csv chinelo --col_id "Código UT" --col_texto "Título---Resumo"
    ```
    *Isso irá gerar `chinelo_resultados_analise_ia.csv` e `chinelo_documentos_sem_termos_ia.csv`.*

### 2. Criação de Matriz (`criar_matriz.py`)

Este script de pós-processamento pega um arquivo de resultados já gerado e o converte em uma matriz binária (Código UT vs. Conceitos).

**Sintaxe do Comando:**

```bash
python scripts/criar_matriz.py <arquivo_de_resultados_entrada> <arquivo_de_matriz_saida>
```

**Exemplo de Uso:**

```bash
python scripts/criar_matriz.py output/chinelo_resultados_analise_ia.csv output/matriz_chinelo.csv
```
*Isso lerá o arquivo de resultados do chinelo e criará a matriz `matriz_chinelo.csv` na pasta `output`.*

## Metodologia: Taxonomia e Scoring

O núcleo da análise é a taxonomia de sustentabilidade definida diretamente no script `analise_sustentabilidade.py`. Ela é organizada em categorias e cada conceito possui um peso que reflete seu impacto.

### Dicionário de Termos de Sustentabilidade

| Foco Principal | Categoria IA | Termos Consolidados | Variações para Busca | Peso | Descrição |
| :--- | :--- | :--- | :--- | :--: | :--- |
| **Materiais Ecológicos** |
| Sustentabilidade | Materiais Ecológicos | natural material, natural plants | `natural material*` OR `natural plant*` | 3 | Refere-se a materiais de origem vegetal ou animal com menor processamento. |
| Sustentabilidade | Materiais Ecológicos | bamboo, wood, paper, coffee, cork, straw | `bamboo` OR `wood` OR `paper` OR `coffee` OR `cork` OR `straw` | 3 | Materiais específicos de origem natural, renovável e/ou reciclada. |
| Sustentabilidade | Materiais Ecológicos | natural rubber | `natural rubber` | 4 | Borracha extraída de fontes vegetais, alternativa à borracha sintética. |
| Sustentabilidade | Materiais Ecológicos | degradable, biodegradable, decomposable | `biodegrad*` OR `degrad*` OR `descompos*` | 5 | Materiais que se decompõem por ação de microrganismos ou processos naturais. |
| Sustentabilidade | Materiais Ecológicos | plant-based, bio-based, bio-derived | `plant-based` OR `plantbased` OR `bio-based` OR `biobased` OR `bio-deriv*` | 5 | Indica que o material tem origem em plantas ou outras fontes biológicas renováveis. |
| Sustentabilidade | Materiais Ecológicos | compostable | `compost*` | 5 | Materiais que se decompõem em condições de compostagem, transformando-se em adubo. |
| **Ciclo de Vida e Gestão de Resíduos** |
| Sustentabilidade | Ciclo de Vida e Gestão de Resíduos | recycle, recycled, recycling, recyclable, recyclability | `recycl*` | 5 | Processo de conversão de resíduos em novos materiais ou produtos. |
| Sustentabilidade | Ciclo de Vida e Gestão de Resíduos | reuse, reused, reusable, repeated use | `reuse*` OR `reusable` OR `repeated use` OR `used repeatedly` OR `used for many times` | 5 | Capacidade de um produto ser utilizado novamente para a mesma ou outra função. |
| Sustentabilidade | Ciclo de Vida e Gestão de Resíduos | disposable | `disposable` | 1 | Refere-se a produtos de uso único, um aspecto chave na gestão de resíduos. |
| Sustentabilidade | Ciclo de Vida e Gestão de Resíduos | waste, scrap, landfill | `waste*` OR `residual` OR `scrap*` OR `landfill*` | 1 | Termos relacionados a resíduos, sobras de produção e aterros sanitários. |
| **Energia e Emissões** |
| Sustentabilidade | Energia e Emissões | energy-saving, renewable energy, sustainable energy, solar energy | `energy-saving` OR `energy saving` OR `saves energy` OR `renewable energy` OR `sustainable energy` OR `solar energy` | 4 | Termos relacionados ao uso de energia limpa, renovável ou à eficiência energética. |
| Sustentabilidade | Energia e Emissões | low-carbon, carbon footprint | `low-carbon` OR `low carbon` OR `carbon footprint` | 4 | Termos relacionados à emissão de carbono e seu impacto. |
| **Eficiência de Recursos** |
| Sustentabilidade | Eficiência de Recursos | economical, cost-effective, cost reduction, inexpensive | `economical` OR `cost-effective` OR `cost effective` OR `cost reduction` OR `low cost` OR `inexpensive` | 2 | Refere-se à eficiência no uso de recursos, resultando em menor custo e desperdício. |
| **Impacto Ambiental, Saúde e Poluição** |
| Sustentabilidade | Impacto Ambiental e Poluição | sustainability, sustainable | `sustainab*` | 5 | O próprio conceito de sustentabilidade. |
| Sustentabilidade | Impacto Ambiental e Poluição | eco friendly, environmentally friendly, environment-protective, ecological material | `eco friendly` OR `eco-friendly` OR `environmentally friendly` OR `environment-friendly` OR `environment protective` OR `ecological material*` | 4 | Expressões que indicam um baixo impacto ou benefício para o meio ambiente. |
| Sustentabilidade | Impacto Ambiental e Poluição | pollution, non-pollutant, reduces emissions, environmental impact | `pollutan*` OR `pollution*` OR `emission*` OR `environmental impact` | 3 | Termos relacionados à poluição, emissões e o impacto ambiental geral. |
| Sustentabilidade | Impacto Ambiental e Poluição | non-toxic, toxicity, health, antibacterial, deodorization | `non-toxic` OR `nontoxic` OR `non-toluene` OR `toxicity` OR `health*` OR `anti-bacter*` OR `antibacterial` OR `deodor*` | 4 | Refere-se à ausência de toxicidade e a benefícios para a saúde. |
| **Design e Durabilidade** |
| Sustentabilidade | Design e Durabilidade | durable, durability, prolonged service life, long working life, sustain wear | `durab*` OR `prolong* life*` OR `service life*` OR `long working life` OR `lengthen* life` OR `sustain wear` | 4 | Refere-se à capacidade do produto de durar mais tempo. |
| Sustentabilidade | Design e Durabilidade | changeable, interchangeable, detachable, modular, design for disassembly | `changeable*` OR `interchangeable*` OR `detachable*` OR `modular*` OR `design for disassembly` | 4 | Conceitos de design que permitem a troca de peças, reparo e desmontagem. |
| Sustentabilidade | Design e Durabilidade | wear-resistant, wear-resisting, anti-wear | `wear-resistan*` OR `wear resistan*` OR `anti-wear` | 3 | Indica que o produto resiste ao desgaste físico do uso contínuo. |
| Sustentabilidade | Design e Durabilidade | lightweight | `lightweight` | 2 | Pode indicar uso mais eficiente de materiais e menor consumo de energia no transporte. |

### Sistema de Scoring

O **`Score_Sustentabilidade`** é calculado para cada documento somando os pesos (`peso_do_termo`) de cada **conceito único** encontrado. Se múltiplas variações de um mesmo conceito (ex: "recycle" e "recycled") são encontradas, o peso daquele conceito é contado apenas uma vez. Isso garante uma pontuação justa que reflete a diversidade de conceitos de sustentabilidade em um documento, e não a mera repetição de palavras.

