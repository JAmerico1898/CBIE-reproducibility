Apêndice. Atualização do índice CBIE para 2024

A.1 Dados de partida e agregação

O ponto de partida é a edição de 2025 do índice de independência do banco central estendido (CBIE) de Romelli (2022, 2024), obtida em cbidata.org (arquivo CBIData_Romelli_2025.xlsx, cobertura 1923 a 2023), com o livro de códigos do autor (CBIData_Romelli_2024_Codebook.pdf). A atualização acrescenta o ano de 2024 para os 42 países da amostra. Cada uma das 42 questões recebe uma das notas previstas no livro de códigos. Cada dimensão (I composição do conselho, II política monetária, III objetivos, IV financiamento do governo, V independência financeira, VI prestação de contas) é a média simples das notas das suas questões, e o índice é a média simples das seis dimensões, sem arredondamento intermediário e com quatro casas decimais no resultado. A variável de reforma (sufixo _ref) vale 1 quando alguma nota da dimensão difere da nota de 2023. Aplicadas aos 2.476 registros oficiais, essas regras reproduzem índice e dimensões com diferença máxima de 0,0003 e as variáveis de reforma em todos os 17.038 casos. Duas escalas dos dados do autor não constam do livro de códigos e foram adotadas: a opção "banco central apenas aconselha o governo" na questão II.1 vale 0,33, e a questão IV.7 tem cinco níveis (0; 0,25; 0,5; 0,75; 1).

A.2 Calibração das regras de codificação em 2023

As regras de codificação foram calibradas em 2023, último ano da série oficial. O codificador leu a legislação vigente em 2023 sem acesso às notas oficiais, e o resultado foi comparado com a série publicada. A unidade de comparação é a célula, isto é, a nota de um país numa questão; uma célula concorda quando a diferença absoluta é inferior a 0,005, o que equivale a nota idêntica, porque as notas são valores discretos com duas casas decimais.

A primeira rodada cobriu os 42 países e as 42 questões (1.764 células) e concordou em 69,7% delas. Cada uma das 535 divergências foi classificada como leitura incorreta da lei (32), escolha do autor diante de cláusula ambígua (480) ou provável erro do autor (23). A primeira classe gerou notas no livro de códigos, a segunda gerou 87 regras de convenção e a terceira foi registrada com o valor do autor mantido. A regra de maior alcance atribui aos 18 membros da área do euro valores comuns em 31 questões a partir do ano de adesão, independentemente da lei nacional.

A segunda rodada, com as regras novas e também sem acesso às notas oficiais, recodificou 15 países escolhidos por concentrarem as dificuldades da primeira: membros da área do euro (Alemanha, Espanha, França, Itália, Letônia, Países Baixos), países em que mais de uma lei regula o banco central (Brasil, Índia, México, Reino Unido), países com reforma recente (Chile, Hungria, Indonésia, Suécia) e a Romênia. A concordância foi de 97,6% das células (615 de 630), acima do limiar de 95% fixado antes do teste. Por dimensão, a concordância foi de 97,1% em I, 98,7% em II, 86,7% em III, 99,2% em IV, 97,2% em V e 100% em VI. No índice agregado, a diferença absoluta média em relação ao valor oficial foi de 0,023, menor que 0,01 em 9 dos 15 países e de no máximo 0,125. As duas maiores diferenças (Brasil, −0,125; Suécia, −0,119) vêm da questão III.1, que sozinha forma a dimensão III e pesa um sexto do índice. Na primeira rodada, a diferença média no índice tinha sido de 0,081.

A taxa de 97,6% mede a capacidade de reproduzir as notas do autor em 2023, no mesmo ano usado para construir as regras; não é uma validação fora da amostra, que para 2024 não é possível porque o autor não publicou notas desse ano. As questões alteradas em 2024 (I.2, I.3, I.8 e I.9) tiveram concordância de 100%, 93,3%, 100% e 93,3% na segunda rodada.

A.3 Procedimento de coleta

Cada país foi processado em cinco passos.

1. As 42 notas oficiais de 2023 são copiadas como valor inicial de 2024.
2. A busca de alterações na lei do banco central em 2024 consulta, no mínimo, a página de marco legal do banco central e o histórico de alterações da lei consolidada no portal oficial de legislação; os pareceres do Banco Central Europeu sobre legislação nacional e, para membros da União Europeia fora da área do euro, o Relatório de Convergência de junho de 2024; os relatórios do FMI de consulta do Artigo IV e de avaliação de salvaguardas; o relatório anual do banco central; buscas na internet em inglês e na língua local; e o catálogo de legislação de cbidata.org. Cada consulta é registrada com endereço, data de acesso e resultado, inclusive quando negativo (325 registros).
3. Com alteração, são reexaminadas apenas as questões cujos artigos a alteração modificou. A nota segue o livro de códigos anotado e as 87 regras de convenção da seção A.2 e se apoia no texto consolidado oficial, com transcrição literal do dispositivo (até 50 palavras). As demais notas de 2023 são mantidas, como faz o autor (Arábia Saudita em 2020, Japão em 1998). Notícias e relatórios de terceiros servem para detectar alterações e não fundamentam nenhuma nota.
4. A reforma é datada pelo ano de promulgação, como na série do autor (a lei do Riksbank, SFS 2022:1568, em vigor em 1º de janeiro de 2023, aparece em 2022). As datas de promulgação e de vigência são registradas separadamente, porque a calibração não testou essa regra de forma direta.
5. Uma nota com fundamento contraditório ou texto legal inacessível recebe a marca de revisão e mantém o valor de 2023. Os scripts do pacote validam o arquivo do país e calculam dimensões, índice e variáveis de reforma.

A.4 Uso de inteligência artificial e revisão

A calibração e a coleta foram executadas pelo modelo de linguagem Claude Opus 5.5 (Anthropic), no ambiente Claude Code, em outubro de 2026, com instruções escritas que contêm o livro de códigos, as 87 regras de convenção, as fontes por país e os passos da seção A.3. O modelo fez as buscas, leu os textos legais, propôs as notas e preencheu o registro de fontes; o cálculo de dimensões, índice e variáveis de reforma é feito por scripts determinísticos. Um dos autores revisou, contra o texto legal oficial, as seis notas alteradas em 2024 e as quatro células marcadas para revisão, e manteve as notas propostas. O resultado de um modelo de linguagem não é determinístico, e uma nova execução das mesmas instruções pode não repetir cada passo. Por isso, o registro da atualização é a trilha de auditoria descrita na seção A.6.

A.5 Resultados

Em 2024, dez países alteraram a lei do banco central, e em três a alteração mudou seis notas. Na Austrália, a Lei nº 96 de 2024 (promulgada em 29/11/2024, em vigor em 1/3/2025), que cria o Monetary Policy Board, levou ao reexame de 11 questões; apenas I.9 mudou (de 0 para 0,5), e o índice passou de 0,424 para 0,430. Na Dinamarca, a Lei nº 1666, de 30/12/2024, alterou os mandatos do conselho; as questões I.2, I.3, I.8 e I.9 mudaram, e o índice passou de 0,606 para 0,636. Na Turquia, a decisão K.2023/212 do Tribunal Constitucional, publicada em 4/6/2024, restabeleceu o mandato de cinco anos do presidente do banco central; I.2 passou de 0 para 0,5, e o índice, de 0,801 para 0,807. Em Alemanha, Canadá, Chipre, Malta, Países Baixos, Singapura e Suécia, os artigos alterados não correspondem a questões do índice ou mantêm a nota anterior.

Nos 39 países sem mudança de nota, o índice de 2024 difere do valor oficial de 2023 em até 0,0002, porque o autor publica a maior parte dos valores com três casas e a atualização armazena quatro. [CHECK: se a base das estimações repetir o valor oficial de 2023 nesses países, descrever essa regra aqui.]

Quatro células estão marcadas para revisão: Turquia I.2, porque a nota decorre de decisão judicial e o portal oficial ainda exibe o dispositivo como revogado; e Austrália I.9, I.12 e II.1, porque a estrutura de dois conselhos não corresponde diretamente às opções do questionário. Na Lituânia, os portais oficiais recusaram o acesso automatizado, e as alterações de 2024 foram avaliadas pelos títulos das leis modificadoras.

A.6 Material para replicação

O material suplementar contém: (i) as instruções de codificação (livro de códigos anotado, 87 regras de convenção, 26 prováveis erros do autor e fontes por país); (ii) os scripts de cálculo, validação e comparação com a série oficial; (iii) um arquivo por país com as 42 notas de 2024 e, para cada nota, a origem (mantida ou reexaminada), o dispositivo legal, a transcrição, o endereço, a data de acesso, as datas de promulgação e de vigência e o grau de confiança; e (iv) os arquivos da calibração de 2023 com a classificação de cada divergência. O material está disponível em https://github.com/JAmerico1898/CBIE-reproducibility. Com esse material, é possível refazer o cálculo a partir das notas, conferir cada nota contra o texto legal citado e repetir a coleta com outro codificador.

Referências

Romelli, D. (2022). The political economy of reforms in central bank design: evidence from a new dataset. Economic Policy, 37(112), 641-688.

Romelli, D. (2024). Trends in central bank independence: a de-jure perspective. BAFFI CAREFIN Centre Research Paper n. 217.
