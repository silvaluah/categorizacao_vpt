# Análise de Sustentabilidade e Materiais em Patentes de Calçados

##  Visão Geral

Este projeto é uma ferramenta de automação para a análise de conteúdo de documentos, focado em duas frentes principais:
1.  **Análise de Sustentabilidade:** Identificar e quantificar conceitos de sustentabilidade em resumos de patentes do setor de calçados, atribuindo um "Score de Sustentabilidade" ponderado a cada documento.
2.  **Análise de Materiais:** Mapear e listar os materiais de fabricação específicos mencionados nos mesmos documentos.

O projeto utiliza dicionários Python customizáveis (taxonomias) para cada tipo de análise, permitindo uma busca flexível por termos e suas variações. Scripts de pós-processamento também estão incluídos para transformar os resultados em formatos de matriz, facilitando análises bibliométricas e visualizações de dados.

### Principais Funcionalidades

-   **Análise Dupla:** Processos paralelos e independentes para conceitos de sustentabilidade e para materiais.
-   **Taxonomia Customizável:** A lógica de classificação reside em dicionários Python de fácil edição.
-   **Scoring Ponderado:** O script de sustentabilidade atribui um score que reflete a relevância dos conceitos encontrados.
-   **Execução Simplificada:** Os scripts principais são configurados internamente para facilitar a execução, sem a necessidade de argumentos de linha de comando.
-   **Geração de Múltiplos Outputs:** Cria relatórios detalhados, listas de documentos não classificados e matrizes binárias para análises aprofundadas.

## Estrutura do Projeto

```
/
├── input/
│   ├── amostra_sustentabilidade.csv
│   └── dataset_chinelo.csv
├── notebooks/
│   ├── analise_exploratoria_termos.ipynb
│   └── analise_termos.ipynb
├── output/
│   ├── materiais/
│   ├── matrizes/
│   ├── sustentabilidade/
│   └── tesauros/
├── scripts/
│   ├── materiais/
│   │   ├── analise_materiais.py
│   │   ├── criar_grupos_materiais.py
│   │   └── criar_matriz_materiais.py
│   └── sustentabilidade/
│       ├── analise_sustentabilidade.py
│       ├── criar_grupos_vpt.py
│       ├── criar_matriz.py
│       └── gerar_tesauro.py
├── .venv/
├── README.md
└── requirements.txt
```

-   **`/input`**: Contém os arquivos de dados brutos.
-   **`/notebooks`**: Jupyter Notebooks para desenvolvimento e exploração.
-   **`/output`**: Diretório principal para todos os arquivos de resultado, organizados em subpastas.
-   **`/scripts`**: Contém os scripts Python de automação, divididos por tema.

## Instalação e Configuração

**1. Clone o Repositório**

```bash
git clone <url-do-seu-repositorio>
cd <nome-do-repositorio>
```

**2. Crie e Ative um Ambiente Virtual**

```bash
# Criar o ambiente
python -m venv .venv

# Ativar no Linux/macOS
source .venv/bin/activate
```

**3. Instale as Dependências**

```bash
pip install -r requirements.txt
```

## Como Usar os Scripts

Todos os comandos devem ser executados a partir do **diretório raiz do projeto**, com o ambiente virtual ativado.

### 1. Análise Principal

Os scripts principais são configurados para rodar sem argumentos. Para analisar um arquivo diferente, **edite a seção `--- CONFIGURAÇÕES FIXAS ---` dentro do próprio arquivo `.py`**.

-   **Para Análise de Sustentabilidade:**
    1.  Edite as configurações no topo da função `main()` em `scripts/sustentabilidade/analise_sustentabilidade.py`.
    2.  Execute o comando:
        ```bash
        python scripts/sustentabilidade/analise_sustentabilidade.py
        ```
    *Isso gerará os arquivos de resultado na pasta `output/sustentabilidade/`.*

-   **Para Análise de Materiais:**
    1.  Edite as configurações no topo da função `main()` em `scripts/materiais/analise_materiais.py`.
    2.  Execute o comando:
        ```bash
        python scripts/materiais/analise_materiais.py
        ```
    *Isso gerará os arquivos de resultado na pasta `output/materiais/`.*

### 2. Pós-processamento (Geração de Matrizes e Grupos)

Estes scripts também foram simplificados para usar configurações fixas. Edite a variável `PREFIXO` dentro de cada script para apontar para o conjunto de dados desejado (ex: "chinelo" ou "amostra").

-   **Para Criar a Matriz de Sustentabilidade:**
    ```bash
    python scripts/sustentabilidade/criar_matriz.py
    ```
    *Gera o arquivo na pasta `output/matrizes/`.*

-   **Para Criar a Matriz de Materiais:**
    ```bash
    python scripts/materiais/criar_matriz_materiais.py
    ```
    *Gera o arquivo na pasta `output/matrizes/`.*

-   **Para Criar Grupos de Sustentabilidade para VantagePoint:**
    ```bash
    python scripts/sustentabilidade/criar_grupos_vpt.py
    ```
    *Gera o arquivo na pasta `output/tesauros/`.*

## Metodologia: Taxonomias

O núcleo da análise reside nos dicionários Python definidos dentro de cada script principal.

### Dicionário de Termos de Sustentabilidade

| Categoria IA | Termos Consolidados | Peso |
| :--- | :--- | :--: |
| Materiais Ecológicos | natural material, natural plants | 3 |
| Materiais Ecológicos | bamboo, wood, paper, coffee, cork, straw | 3 |
| Materiais Ecológicos | natural rubber | 4 |
| Materiais Ecológicos | degradable, biodegradable, decomposable | 5 |
| Materiais Ecológicos | plant-based, bio-based, bio-derived | 5 |
| Materiais Ecológicos | compostable | 5 |
| Ciclo de Vida e Gestão de Resíduos | recycle, recycled, recycling, recyclable, recyclability | 5 |
| Ciclo de Vida e Gestão de Resíduos | reuse, reused, reusable, repeated use | 5 |
| Ciclo de Vida e Gestão de Resíduos | disposable | 1 |
| Ciclo de Vida e Gestão de Resíduos | waste, scrap, landfill | 1 |
| Energia e Emissões | energy-saving, renewable energy, sustainable energy, solar energy | 4 |
| Energia e Emissões | low-carbon, carbon footprint | 4 |
| Eficiência de Recursos | economical, cost-effective, cost reduction, inexpensive | 2 |
| Impacto Ambiental e Poluição | sustainability, sustainable | 5 |
| Impacto Ambiental e Poluição | eco friendly, environmentally friendly, environment-protective, ecological material | 4 |
| Impacto Ambiental e Poluição | pollution, non-pollutant, reduces emissions, environmental impact | 3 |
| Impacto Ambiental e Poluição | non-toxic, toxicity, health, antibacterial, deodorization | 4 |
| Design e Durabilidade | durable, durability, prolonged service life, long working life, sustain wear | 4 |
| Design e Durabilidade | changeable, interchangeable, detachable, modular, design for disassembly | 4 |
| Design e Durabilidade | wear-resistant, wear-resisting, anti-wear | 3 |
| Design e Durabilidade | lightweight | 2 |
| Manutenção e Higiene | Deodorization, Higiene Ativa, Fácil Limpeza | 3 |
| Qualidade e Segurança | Segurança, Proteção | 2 |

### Dicionário de Materiais

| Categoria | Termos Consolidados |
| :--- | :--- |
| Polímeros e Plásticos | Rubber (Borracha) |
| Polímeros e Plásticos | Plastic (Plástico) |
| Polímeros e Plásticos | Polymer / Polymeric / Elastomer |
| Polímeros e Plásticos | EVA (Ethylene-vinyl acetate) |
| Polímeros e Plásticos | PVC (Polyvinyl chloride) |
| Polímeros e Plásticos | Polyurethane / TPU |
| Polímeros e Plásticos | Resin (Resina) |
| Polímeros e Plásticos | Latex / Neoprene / Silicone |
| Polímeros e Plásticos | Nylon / Polyamide |
| Polímeros e Plásticos | Polyester / Polyesters |
| Polímeros e Plásticos | Acrylic / Polyacryl |
| Polímeros e Plásticos | Polyolefin / POE |
| Polímeros e Plásticos | Polylactic Acid (PLA) |
| Polímeros e Plásticos | Thermoplastic / TPE |
| Origem Natural - Vegetal | Bamboo |
| Origem Natural - Vegetal | Charcoal (Carvão) |
| Origem Natural - Vegetal | Wood |
| Origem Natural - Vegetal | Cork |
| Origem Natural - Vegetal | Straw |
| Origem Natural - Vegetal | Cotton |
| Origem Natural - Vegetal | Plant Fibers (Fibras Vegetais) |
| Origem Natural - Vegetal | Paper / Cardboard (Papel / Papelão) |
| Origem Natural - Vegetal | Grains / Seeds (Grãos / Sementes) |
| Origem Natural - Vegetal | Loofah / Vegetable Sponge |
| Origem Natural - Animal | Leather (Couro) |
| Origem Natural - Animal | Wool (Lã) |
| Origem Natural - Animal | Silk (Seda) |
| Minerais e Cerâmicas | Ceramics / Graphene / Carbon / Tourmaline |
| Minerais e Cerâmicas | Stones (Pedras) |
| Metais | Magnet / Metal / Steel / Copper |
| Aditivos e Ingredientes | Aditivos Naturais (Sabão) |
| Componentes Gerais | Fiber / Fibre / Yarn / Strand |
| Componentes Gerais | Foam / Sponge (Espuma) |
| Componentes Gerais | Gel |
| Componentes Gerais | Adhesive / Glue (Adesivo) |
| Componentes Gerais | Textile / Fabric / Knit / Layer (Têxtil) |
| Componentes Gerais | Spring (Mola) |
| Componentes Gerais | Pigment / Dye / Ink (Pigmento / Tinta) |