# Simulação espacial da dengue — SIR–SI e autômatos celulares

Projeto acadêmico de Epidemiologia Computacional e Autômatos Celulares. Simula a interação entre humanos e vetores em duas grades 50 × 50 e compara três cenários hipotéticos de redução de contato.

## Objetivo

Demonstrar como regras locais e transições epidemiológicas dão origem a curvas de prevalência. O modelo humano tem estados S (suscetível), I (infectante) e R (recuperado); o vetor tem estados S e I. A transição de vetor infectante para suscetível significa morte e reposição. Não há transmissão direta entre humanos.

As duas camadas interagem por proximidade espacial usando nove posições (centro + oito vizinhos), com bordas periódicas e atualização síncrona. A proximidade foi escolhida como dimensão de similaridade; a correspondência com o capítulo específico de autômatos indicado pelo professor deve ser confirmada.

## Executar

Use Python 3.11 ou superior (testado com Python 3.12.16).

No Windows (PowerShell):

```powershell
py -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe main.py
.venv\Scripts\python.exe -m unittest discover -s tests -v
```

No Linux/macOS:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python main.py
.venv/bin/python -m unittest discover -s tests -v
```

Não é necessário GPU, acesso à internet durante a simulação ou banco de dados.

## Parâmetros do artigo

| Parâmetro | Valor |
|---|---:|
| Grade por população | 50 × 50 (2.500 unidades) |
| Humanos infectantes iniciais | 10 |
| Vetores infectantes iniciais | 0 |
| Horizonte | 180 dias |
| Taxas basais hipotéticas βh e βv | 0,45/dia |
| Recuperação humana γ | 1/7 por dia |
| Reposição vetorial μ | 1/14 por dia |
| Intensidade relativa q | 1,00; 0,75; 0,50 |
| Repetições por cenário | 30 |
| Sementes | 1000 a 1029 |

Cada probabilidade diária é da forma 1 − exp(−taxa). Para infecção a taxa é multiplicada pela intensidade de contato e pela fração infectante da vizinhança da camada oposta. Os parâmetros são sintéticos e não calibrados.

## Resultados reproduzidos

| Contato | Novas infecções humanas (%) | DP (p.p.) | Pico humano médio (%) | Dia mediano do pico |
|---:|---:|---:|---:|---:|
| 100% | 99,47 | 0,08 | 13,39 | 53,5 |
| 75% | 98,33 | 0,89 | 9,26 | 78,5 |
| 50% | 39,84 | 13,89 | 2,91 | 133,5 |

Novas infecções são calculadas até o dia 180, excluindo os dez humanos inicialmente infectantes. O pico é a média dos máximos de cada repetição. Os valores não representam uma previsão real ou uma estimativa de eficácia de uma intervenção.

![Curvas simuladas](results/figura_1.png)

## Arquivos

- `main.py`: execução dos 90 experimentos, cálculo dos indicadores e geração dos gráficos.
- `src/modelo.py`: regras de transição local do autômato SIR–SI.
- `tests/test_modelo.py`: testes de conservação, reprodutibilidade, ausência de contato e bordas.
- `results/resumo.csv`: indicadores da Tabela 1.
- `results/repeticoes.csv`: métricas individuais das 90 repetições.
- `results/historico.csv`: contagens diárias dos cinco compartimentos.
- `results/figura_1.png`: gráfico da Figura 1.
- `artigo/Artigo_Dengue_SIR_SI.pdf`: artigo em versão preliminar.
- `PROMPTS_IA.md`: registro do uso de IA.

Os CSVs usam vírgula como delimitador e ponto decimal.

## Publicação no GitHub

Crie um repositório chamado `dengue-sir-si` no seu perfil. Se usar Git local, abra o terminal nesta pasta e execute:

```bash
git init
git add .
git commit -m "Implementa modelo espacial SIR-SI para dengue"
git branch -M main
git remote add origin https://github.com/SEU-USUARIO/dengue-sir-si.git
git push -u origin main
```

Substitua SEU-USUARIO pelo seu perfil. Crie o repositório vazio, sem README inicial. Antes da entrega, substitua o PDF preliminar pelo artigo com o nome do autor e o URL real do GitHub, e insira esse endereço na planilha da disciplina. Não publique dados pessoais de terceiros ou links privados da turma.

## Referências e limitações

- Keeling & Rohani (2008), *Modeling Infectious Diseases in Humans and Animals*, capítulos 1 e 2. https://doi.org/10.1515/9781400841035
- *Numerical study on fractional order nonlinear SIR-SI model for dengue fever epidemics*, Scientific Reports (2025). https://doi.org/10.1038/s41598-025-16599-w
- Alves, Lana & Coelho (2021). *A Framework for Weather-Driven Dengue Virus Transmission Dynamics in Different Brazilian Regions*. https://doi.org/10.3390/ijerph18189493

O projeto implementa um autômato próprio com probabilidades discretas, não reproduz o modelo de ordem fracionária do artigo de referência. Não representa incubação, mobilidade, clima, heterogeneidade populacional ou múltiplos sorotipos. Uso exclusivamente acadêmico.
