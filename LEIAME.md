# Material suplementar: atualização do índice CBIE para 2024 (versão em português)

Este material acompanha a nota metodológica sobre a extensão para 2024 do índice de independência do banco central estendido (CBIE) de Romelli (2022, 2024), nos 42 países da amostra. Ele permite refazer o cálculo a partir das notas, conferir cada nota contra o texto legal citado e repetir a calibração e a coleta com outro codificador.

## Conteúdo

| Pasta | Conteúdo | Seção da nota |
|---|---|---|
| `nota_metodologica/` | Nota metodológica (.md e .docx) | todas |
| `metodo/SKILL.md` | Instruções completas dadas ao codificador: modos de calibração e de coleta, fontes mínimas, regras de evidência | A.3, A.4 |
| `metodo/references/codebook.md` | Livro de códigos anotado: as 42 questões, opções e notas de codificação | A.1, A.2 |
| `metodo/references/conventions.md` | As 87 regras de convenção derivadas da calibração, incluindo os valores comuns da área do euro e a regra de datação | A.2, A.3 |
| `metodo/references/suspected-author-errors.md` | Os 26 casos classificados como provável erro do autor (valor do autor mantido) | A.2 |
| `metodo/references/country-sources.md` | Leis e portais oficiais consultados por país | A.3 |
| `metodo/references/aggregation.md`, `questions.json` | Fórmulas de agregação, escalas e variáveis de reforma | A.1 |
| `metodo/templates/` | Instrução por país e ano dada ao codificador e modelo do arquivo de resultado | A.3, A.4 |
| `metodo/scripts/` | Scripts de extração, cálculo, validação e comparação (Python 3, sem dependências além de `openpyxl` para a extração) | A.1, A.2 |
| `dados_2024/<ISO3>/2024.json` | Um arquivo por país: as 42 notas de 2024 e, para cada nota, a origem (mantida de 2023 ou reexaminada), o dispositivo legal, a transcrição, o endereço, a data de acesso, as datas de promulgação e de vigência, o grau de confiança e a marca de revisão; o registro das fontes consultadas, inclusive as buscas sem resultado | A.3, A.5 |
| `dados_2024/cbie_2024.csv` | Índice, dimensões, questões e variáveis de reforma de 2024 dos 42 países, no formato do arquivo oficial | A.5 |
| `calibracao_2023/rodada1/` | Codificação cega de 2023 dos 42 países, registro da classificação das 535 divergências (`training-log.md`) e relatórios de adjudicação por grupo de questões | A.2 |
| `calibracao_2023/rodada2/` | Codificação cega de 2023 dos 15 países da segunda rodada, instrução dada ao codificador e relatório de concordância (`diff-report.md`) | A.2 |

Os dados de Romelli não são redistribuídos aqui. O livro de códigos original (CBIData_Romelli_2024_Codebook.pdf) e a série oficial (CBIData_Romelli_2025.xlsx) estão em https://cbidata.org.

## Como reproduzir

Os comandos abaixo rodam dentro de `metodo/scripts/`.

1. Baixe `CBIData_Romelli_2025.xlsx` de cbidata.org e gere as séries de referência dos 42 países (`references/benchmark-2023.csv` e `references/history.csv`):

   ```
   python -I extrair_referencias.py CBIData_Romelli_2025.xlsx
   ```

2. Confira que as fórmulas de agregação reproduzem os valores oficiais de 2023 (resultado esperado: diferença máxima de 0,0003):

   ```
   python -I compute_index.py --selftest
   ```

3. Refaça a medida de concordância da calibração (resultado esperado: 0,6967 na primeira rodada, com 1.764 células, e 0,9762 na segunda, com 630 células):

   ```
   python -I compare_benchmark.py --train-dir ../../calibracao_2023/rodada1 --out rodada1.md
   python -I compare_benchmark.py --train-dir ../../calibracao_2023/rodada2 --out rodada2.md
   ```

4. Valide os arquivos de 2024 e recalcule dimensões, índice e variáveis de reforma a partir das notas (o resultado deve coincidir com `dados_2024/cbie_2024.csv`):

   ```
   python -I validate_country_file.py ../../dados_2024/BRA/2024.json
   python -I compute_index.py ../../dados_2024/BRA/2024.json
   ```

5. Para repetir a coleta com outro codificador, humano ou modelo de linguagem, use `metodo/SKILL.md` (modo COLLECT) e `metodo/templates/worker_brief.md`. Para cada país, o passo inicial é `python -I compute_index.py --init <ISO3> 2024 --out <arquivo>`, que copia as notas oficiais de 2023.

Os passos 1 a 4 foram executados sobre esta pasta antes da publicação e deram os resultados indicados.

## Observações

- A codificação foi feita pelo modelo Claude Opus 5.5 (Anthropic), no ambiente Claude Code, em outubro de 2026. Um dos autores revisou, contra o texto legal oficial, as seis notas alteradas em 2024 e as quatro células marcadas para revisão. O resultado do modelo não é determinístico; o registro da atualização são os arquivos de `dados_2024/`.
- As instruções em `metodo/` também descrevem o ano de 2025 e Hong Kong, que o codificador processou na mesma execução. A nota metodológica e esta pasta cobrem apenas 2024 e os 42 países da série oficial.
- Caminhos locais da máquina original aparecem como `<PASTA_DO_PROJETO>` ou `<PASTA_TEMPORARIA>`.

## Referências

Romelli, D. (2022). The political economy of reforms in central bank design: evidence from a new dataset. Economic Policy, 37(112), 641-688.

Romelli, D. (2024). Trends in central bank independence: a de-jure perspective. BAFFI CAREFIN Centre Research Paper n. 217.
