# TDE_148695_148677_148692
Projeto Final de Fundamentos de Programação do Grupo LTDE04
# Acompanhamento de Aprendizagem Digital

Aplicação de consola desenvolvida em Python segundo o paradigma de Programação Orientada a Objetos (POO) para acompanhar o desempenho de alunos numa plataforma digital de aprendizagem, calcular indicadores individuais, comparar alunos e gerir metas de aprendizagem.

## Autores

| Nome | Número | Curso |
|---|---|---|
| Cátia Flores | 148677 | Tecnologias Digitais Educativas |
| Gonçalo Lopes | 148692 | Tecnologias Digitais Educativas |
| Rodrigo Conceição | 148695 | Tecnologias Digitais Educativas |

## Funcionalidades

1. **Carregar datasets (`RF1`)** — Lê e valida os ficheiros `alunos.csv`, `atividades.csv` e `resultados.csv`, reportando registos carregados e rejeitados, com carregamento atómico (mantém os dados anteriores caso falte algum ficheiro).
2. **Listar alunos (`RF2`)** — Lista todos os alunos ou filtra por turma, sempre ordenados alfabeticamente pelo nome.
3. **Consultar indicadores de um aluno (`RF3`)** — Mostra o estado de todas as atividades do aluno e os seus três indicadores principais.
4. **Comparar dois alunos (`RF4`)** — Apresenta uma tabela comparativa lado a lado dos indicadores de dois alunos distintos.
5. **Criar meta de aprendizagem (`RF5`)** — Permite definir metas com código único, nome, indicador, relação (`>`, `<`, `==`, `>=`, `<=`) e valor objetivo validado.
6. **Listar metas (`RF6`)** — Apresenta todas as metas criadas pela respetiva ordem de criação.
7. **Editar meta (`RF7`)** — Permite alterar nome, indicador, relação ou valor objetivo mantendo o código inalterado, com revalidação automática dos limites quando o indicador muda.
8. **Apagar meta (`RF8`)** — Remove uma meta pelo código e apresenta as metas restantes.
9. **Visualizar alunos que cumprem uma meta (`RF9`)** — Lista os alunos que cumprem a condição da meta selecionada (por ordem alfabética) e indica quantos alunos não têm dados no indicador.

## Indicadores Calculados

* **Taxa de conclusão (%):** percentagem de atividades com estado `concluida` face ao total de atividades carregadas.
* **Classificação média (0 a 100):** média aritmética das classificações válidas em atividades concluídas (distinguindo ausência de classificação de nota `0.00`).
* **Tempo total de participação (min):** soma do tempo registado em todas as atividades com participação do aluno (`concluida` e `em_curso`).

## Estrutura do Projeto

```text
.
├── data/
│   ├── alunos.csv
│   ├── atividades.csv
│   └── resultados.csv
└── src/
    ├── aluno.py          # Classe Aluno
    ├── atividade.py      # Classe Atividade
    ├── gestor.py         # Classe Gestor (lógica de negócio e cálculos)
    ├── gestorDados.py    # Classe GestorDados (leitura e validação dos CSV)
    ├── main.py           # Classe Main (menu principal e ponto de entrada)
    ├── meta.py           # Classe Meta (regras e avaliação de metas)
    └── resultado.py      # Classe Resultado
