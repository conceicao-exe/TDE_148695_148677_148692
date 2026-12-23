import csv
import os
import aluno
import atividade
import resultado

# Constantes
TIPOS_PERMITIDOS = {"quiz", "exercicio", "video", "leitura"}
ESTADOS_PERMITIDOS = {"em_curso", "concluida"}


# Responsável pela leitura e validação dos três ficheiros CSV
class GestorDados:
    # Importámos e usámos o OS para que os ficheiros consigam ser importados independentemente da pasta do user
    def __init__(self, caminho_alunos=None, caminho_atividades=None, caminho_resultados=None):
        pasta_atual = os.path.dirname(os.path.abspath(__file__))

        if os.path.isdir(os.path.join(pasta_atual, "data")):
            pasta_data = os.path.join(pasta_atual, "data")
        elif os.path.isdir(os.path.join(os.path.dirname(pasta_atual), "data")):
            pasta_data = os.path.join(os.path.dirname(pasta_atual), "data")
        else:
            pasta_data = "data"

        if caminho_alunos is None:
            caminho_alunos = os.path.join(pasta_data, "alunos.csv")
        if caminho_atividades is None:
            caminho_atividades = os.path.join(pasta_data, "atividades.csv")
        if caminho_resultados is None:
            caminho_resultados = os.path.join(pasta_data, "resultados.csv")

        # Guarda o caminho de cada ficheiro CSV como atributo de instância
        self.caminho_alunos = caminho_alunos
        self.caminho_atividades = caminho_atividades
        self.caminho_resultados = caminho_resultados

    def ler_linhas_csv(self, caminho):
        # Apanha o erro caso o ficheiro não exista
        try:
            linhas = []
            with open(caminho, "r", encoding="utf-8") as ficheiro:
                leitor_csv = csv.reader(ficheiro, delimiter=";")
                # Ignora a primeira linha (cabeçalho) e protege caso o ficheiro esteja vazio
                try:
                    next(leitor_csv)
                except StopIteration:
                    return (True, linhas)
                # For - Percorre cada linha do ficheiro e guarda-a na lista
                for linha in leitor_csv:
                    linhas.append(linha)
            # Devolve True e a lista com todas as linhas lidas
            return (True, linhas)
        except FileNotFoundError:
            print(f"Erro: ficheiro não encontrado ({caminho}).")
            return (False, [])

    # Carrega e valida alunos.csv - (cabeçalho: codigo_aluno;nome;turma)
    # Devolve um tuple - (sucesso, lista_alunos, total_carregados, total_rejeitados)
    def carregar_alunos(self):
        # Desempacota o tuple devolvido por ler_linhas_csv
        sucesso, linhas = self.ler_linhas_csv(self.caminho_alunos)
        if sucesso == False:
            return (False, [], 0, 0)

        lista_alunos = []
        # Conjunto para detetar códigos de aluno duplicados
        codigos_vistos = set()
        rejeitados = 0
        # Começa em 1 porque a linha 1 do ficheiro era o cabeçalho
        num_linha = 1

        for linha in linhas:
            num_linha = num_linha + 1

            # Verifica se a linha tem exatamente 3 campos
            if len(linha) != 3:
                print(f"[alunos.csv - linha {num_linha}] Rejeitada: linha mal formada.")
                rejeitados = rejeitados + 1
                continue

            codigo = linha[0].strip().upper()
            nome = linha[1].strip()
            turma = linha[2].strip()

            # Em alunos.csv todos os campos são obrigatórios
            if codigo == "" or nome == "" or turma == "":
                print(f"[alunos.csv - linha {num_linha}] Rejeitada: campo obrigatório vazio.")
                rejeitados = rejeitados + 1
                continue

            # Rejeita códigos repetidos, mantendo o primeiro registo válido
            if codigo in codigos_vistos:
                print(f"[alunos.csv - linha {num_linha}] Rejeitada: código de aluno duplicado ({codigo}).")
                rejeitados = rejeitados + 1
                continue

            # Regista o código válido e adiciona o objeto Aluno à lista
            codigos_vistos.add(codigo)
            novo_aluno = aluno.Aluno(codigo, nome, turma)
            lista_alunos.append(novo_aluno)

        return (True, lista_alunos, len(lista_alunos), rejeitados)

    # Carrega e valida atividades.csv - (codigo_atividade;titulo;tema;tipo;duracao_prevista_min)
    # Devolve um tuple - (sucesso, lista_atividades, total_carregados, total_rejeitados)
    def carregar_atividades(self):
        sucesso, linhas = self.ler_linhas_csv(self.caminho_atividades)
        if sucesso == False:
            return (False, [], 0, 0)

        lista_atividades = []
        # Conjunto para detetar códigos de atividade duplicados
        codigos_vistos = set()
        rejeitados = 0
        num_linha = 1

        for linha in linhas:
            num_linha = num_linha + 1

            # Verifica se a linha tem exatamente 5 campos
            if len(linha) != 5:
                print(f"[atividades.csv - linha {num_linha}] Rejeitada: linha mal formada.")
                rejeitados = rejeitados + 1
                continue

            codigo = linha[0].strip().upper()
            titulo = linha[1].strip()
            tema = linha[2].strip()
            tipo = linha[3].strip()
            duracao_texto = linha[4].strip()

            # Em atividades.csv todos os campos são obrigatórios
            if codigo == "" or titulo == "" or tema == "" or tipo == "" or duracao_texto == "":
                print(f"[atividades.csv - linha {num_linha}] Rejeitada: campo obrigatório vazio.")
                rejeitados = rejeitados + 1
                continue

            # Rejeita códigos de atividade repetidos
            if codigo in codigos_vistos:
                print(f"[atividades.csv - linha {num_linha}] Rejeitada: código de atividade duplicado ({codigo}).")
                rejeitados = rejeitados + 1
                continue

            # Verifica se o tipo pertence ao conjunto permitido - (quiz, exercicio, video, leitura)
            if tipo not in TIPOS_PERMITIDOS:
                print(f"[atividades.csv - linha {num_linha}] Rejeitada: tipo inválido ({tipo}).")
                rejeitados = rejeitados + 1
                continue

            # Converte a duração prevista para float 
            try:
                duracao = float(duracao_texto)
            except ValueError:
                print(f"[atividades.csv - linha {num_linha}] Rejeitada: duração prevista não é um número.")
                rejeitados = rejeitados + 1
                continue

            if duracao <= 0:
                print(f"[atividades.csv - linha {num_linha}] Rejeitada: duração prevista deve ser superior a zero.")
                rejeitados = rejeitados + 1
                continue

            # Regista o código válido e cria o objeto Atividade
            codigos_vistos.add(codigo)
            nova_atividade = atividade.Atividade(codigo, titulo, tema, tipo, duracao)
            lista_atividades.append(nova_atividade)

        return (True, lista_atividades, len(lista_atividades), rejeitados)

    # Carrega e valida resultados.csv - (codigo_aluno;codigo_atividade;estado;classificacao;tempo_gasto_min)
    # Recebe lista_alunos e lista_atividades para validar se as referências existem
    # Devolve um tuple - (sucesso, lista_resultados, total_carregados, total_rejeitados)
    def carregar_resultados(self, lista_alunos, lista_atividades):
        sucesso, linhas = self.ler_linhas_csv(self.caminho_resultados)
        if sucesso == False:
            return (False, [], 0, 0)

        # Cria conjuntos com os códigos válidos de alunos e atividades - usando getters
        codigos_alunos_validos = set()
        for a in lista_alunos:
            codigos_alunos_validos.add(a.get_codigo_aluno().upper())

        codigos_atividades_validos = set()
        for at in lista_atividades:
            codigos_atividades_validos.add(at.get_codigo_atividade().upper())

        lista_resultados = []
        # Conjunto de tuples - (codigo_aluno, codigo_atividade) para impedir pares repetidos
        pares_vistos = set()
        rejeitados = 0
        num_linha = 1

        for linha in linhas:
            num_linha = num_linha + 1

            # Verifica se a linha tem exatamente 5 campos
            if len(linha) != 5:
                print(f"[resultados.csv - linha {num_linha}] Rejeitada: linha mal formada.")
                rejeitados = rejeitados + 1
                continue

            cod_aluno = linha[0].strip().upper()
            cod_atividade = linha[1].strip().upper()
            estado = linha[2].strip()
            classif_texto = linha[3].strip()
            tempo_texto = linha[4].strip()

            if cod_aluno == "" or cod_atividade == "" or estado == "" or tempo_texto == "":
                print(f"[resultados.csv - linha {num_linha}] Rejeitada: campo obrigatório vazio.")
                rejeitados = rejeitados + 1
                continue

            if cod_aluno not in codigos_alunos_validos:
                print(f"[resultados.csv - linha {num_linha}] Rejeitada: aluno inexistente ({cod_aluno}).")
                rejeitados = rejeitados + 1
                continue

            if cod_atividade not in codigos_atividades_validos:
                print(f"[resultados.csv - linha {num_linha}] Rejeitada: atividade inexistente ({cod_atividade}).")
                rejeitados = rejeitados + 1
                continue

            # Rejeita se já existir um resultado para o mesmo par aluno/atividade
            par = (cod_aluno, cod_atividade)
            if par in pares_vistos:
                print(f"[resultados.csv - linha {num_linha}] Rejeitada: resultado duplicado para ({cod_aluno}, {cod_atividade}).")
                rejeitados = rejeitados + 1
                continue

            if estado not in ESTADOS_PERMITIDOS:
                print(f"[resultados.csv - linha {num_linha}] Rejeitada: estado inválido ({estado}).")
                rejeitados = rejeitados + 1
                continue

            try:
                tempo = float(tempo_texto)
            except ValueError:
                print(f"[resultados.csv - linha {num_linha}] Rejeitada: tempo gasto não é um número.")
                rejeitados = rejeitados + 1
                continue

            if tempo < 0:
                print(f"[resultados.csv - linha {num_linha}] Rejeitada: tempo gasto não pode ser negativo.")
                rejeitados = rejeitados + 1
                continue

            if classif_texto == "":
                classificacao = None
            else:
                # Só atividades concluídas podem ter classificação preenchida
                if estado != "concluida":
                    print(f"[resultados.csv - linha {num_linha}] Rejeitada: atividade em_curso não pode ter classificação.")
                    rejeitados = rejeitados + 1
                    continue

                try:
                    classificacao = float(classif_texto)
                except ValueError:
                    print(f"[resultados.csv - linha {num_linha}] Rejeitada: classificação não é um número.")
                    rejeitados = rejeitados + 1
                    continue

                if classificacao < 0 or classificacao > 100:
                    print(f"[resultados.csv - linha {num_linha}] Rejeitada: classificação fora de 0 a 100.")
                    rejeitados = rejeitados + 1
                    continue

            pares_vistos.add(par)
            novo_resultado = resultado.Resultado(cod_aluno, cod_atividade, estado, classificacao, tempo)
            lista_resultados.append(novo_resultado)

        return (True, lista_resultados, len(lista_resultados), rejeitados)