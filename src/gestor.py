import gestorDados
import meta


# Classe central que gere as listas de objetos, os cálculos e as funcionalidades
class Gestor:
    def __init__(self):
        self.lista_alunos = []
        self.lista_atividades = []
        self.lista_resultados = []
        self.lista_metas = []
        self.dados_carregados = False
        # Cria o objeto GestorDados para ler e validar os três ficheiros CSV
        self.gestor_dados = gestorDados.GestorDados()

    def get_dados_carregados(self):
        return self.dados_carregados

    def procurar_aluno(self, codigo_aluno):
        codigo_procurado = str(codigo_aluno).strip().upper()
        for a in self.lista_alunos:
            if a.get_codigo_aluno().upper() == codigo_procurado:
                return a
        return None

    def ordenar_alunos_por_nome(self, lista_original):
        # Cria uma cópia da lista para não alterar a lista original
        lista_ordenada = []
        for a in lista_original:
            lista_ordenada.append(a)

        total = len(lista_ordenada)
        for i in range(total):
            for j in range(i + 1, total):
                if lista_ordenada[i].get_nome().lower() > lista_ordenada[j].get_nome().lower():
                    temp = lista_ordenada[i]
                    lista_ordenada[i] = lista_ordenada[j]
                    lista_ordenada[j] = temp

        return lista_ordenada

    def obter_turmas(self):
        turmas = []
        for a in self.lista_alunos:
            turma_atual = a.get_turma()
            if turma_atual not in turmas:
                turmas.append(turma_atual)
        turmas.sort()
        return turmas

    #
    # RF1 - Carregar datasets
    #

    def carregar_datasets(self):
        print()
        print("CARREGAR DATASETS")
        print()

        sucesso_alunos, novos_alunos, carreg_alunos, rej_alunos = self.gestor_dados.carregar_alunos()
        sucesso_ativ, novas_ativ, carreg_ativ, rej_ativ = self.gestor_dados.carregar_atividades()

        if sucesso_alunos == False or sucesso_ativ == False:
            print()
            print("Carregamento cancelado: faltam ficheiros obrigatórios.")
            if self.dados_carregados == True:
                print("Os dados anteriormente carregados foram mantidos.")
            print()
            return

        sucesso_res, novos_res, carreg_res, rej_res = self.gestor_dados.carregar_resultados(novos_alunos, novas_ativ)

        if sucesso_res == False:
            print()
            print("Carregamento cancelado: faltam ficheiros obrigatórios.")
            if self.dados_carregados == True:
                print("Os dados anteriormente carregados foram mantidos.")
            print()
            return

        self.lista_alunos = novos_alunos
        self.lista_atividades = novas_ativ
        self.lista_resultados = novos_res
        self.dados_carregados = True

        print("Datasets carregados com sucesso!")
        print()
        print(f"{'FICHEIRO':<16} {'CARREGADOS':<12} {'REJEITADOS'}")
        print(f"{'alunos.csv':<16} {carreg_alunos:<12} {rej_alunos}")
        print(f"{'atividades.csv':<16} {carreg_ativ:<12} {rej_ativ}")
        print(f"{'resultados.csv':<16} {carreg_res:<12} {rej_res}")
        print()

    #
    # RF2 - Listar alunos (todos ou filtrados por turma, ordenados por nome)
    #

    def listar_alunos(self):
        sair_submenu = False
        while sair_submenu == False:
            print()
            print("LISTAR ALUNOS")
            print()
            print("1  Todos os alunos")
            print("2  Filtrar por turma")
            print("0  Voltar ao menu principal")
            print()

            try:
                opcao = int(input("Escolha uma opção: "))
            except ValueError:
                print("A opção tem que ser um número.")
                continue

            if opcao == 1:
                alunos_ordenados = self.ordenar_alunos_por_nome(self.lista_alunos)
                print()
                if len(alunos_ordenados) == 0:
                    print("Não existem alunos carregados.")
                else:
                    print(f"{'CÓDIGO':<8} {'NOME':<22} {'TURMA'}")
                    for a in alunos_ordenados:
                        print(a)
                    print()
                    print(f"Total de alunos listados: {len(alunos_ordenados)}")
                print()
                input("Prima Enter para voltar à listagem: ")

            elif opcao == 2:
                turmas = self.obter_turmas()
                if len(turmas) == 0:
                    print("Não existem turmas disponíveis.")
                    continue

                voltar_turmas = False
                while voltar_turmas == False:
                    print()
                    print("FILTRAR POR TURMA")
                    print()
                    for i in range(len(turmas)):
                        print(f"{i + 1} - {turmas[i]}")
                    print("0 - Voltar atrás")
                    print()

                    try:
                        opcao_turma = int(input("Introduza a sua opção: "))
                    except ValueError:
                        print("Erro: a opção tem que ser um número.")
                        continue

                    if opcao_turma == 0:
                        voltar_turmas = True

                    elif opcao_turma >= 1 and opcao_turma <= len(turmas):
                        turma_escolhida = turmas[opcao_turma - 1]

                        alunos_filtrados = []
                        for a in self.lista_alunos:
                            if a.get_turma() == turma_escolhida:
                                alunos_filtrados.append(a)

                        alunos_ordenados = self.ordenar_alunos_por_nome(alunos_filtrados)

                        print()
                        print(f"ALUNOS DA TURMA {turma_escolhida}")
                        print()
                        print(f"{'CÓDIGO':<8} {'NOME':<22} {'TURMA'}")
                        for a in alunos_ordenados:
                            print(a)
                        print()
                        print(f"Total de alunos listados: {len(alunos_ordenados)}")
                        print()
                        input("Prima Enter para voltar: ")

                    else:
                        print("Opção inválida. Escolha uma opção da lista.")

            elif opcao == 0:
                sair_submenu = True
            else:
                print("Opção inválida.")

    #
    # Método para calcular indicadores de um aluno, usado em consultar_aluno() e comparar_alunos() e nas metas
    #
    
    def calcular_indicadores(self, codigo_aluno):
        codigo_procurado = str(codigo_aluno).strip().upper()

        # Contadores e acumuladores
        total_atividades = len(self.lista_atividades)
        atividades_concluidas = 0
        soma_classificacoes = 0.0
        num_classificacoes = 0
        tempo_total = 0.0

        for r in self.lista_resultados:
            if r.get_codigo_aluno().upper() == codigo_procurado:
                tempo_total = tempo_total + r.get_tempo_gasto_min()

                if r.get_estado() == "concluida":
                    atividades_concluidas = atividades_concluidas + 1
                    nota = r.get_classificacao()
                    if nota != None:
                        soma_classificacoes = soma_classificacoes + nota
                        num_classificacoes = num_classificacoes + 1

        try:
            taxa_conclusao = (atividades_concluidas / total_atividades) * 100
        except ZeroDivisionError:
            # Sem atividades carregadas = a taxa de conclusão é None (sem dados)
            taxa_conclusao = None

        try:
            classificacao_media = soma_classificacoes / num_classificacoes
        except ZeroDivisionError:
            # Sem classificações válidas = a média é None (sem dados)
            classificacao_media = None

        indicadores = {
            "taxa_conclusao": taxa_conclusao,
            "classificacao_media": classificacao_media,
            "tempo_total": tempo_total
        }
        return indicadores

    #
    # RF3 - Consultar indicadores de um aluno
    #

    def consultar_aluno(self):
        print()
        print("CONSULTAR ALUNO")
        print()
        codigo = input("Introduza o código do aluno (ou 0 para voltar): ")

        if codigo.strip() == "0":
            return

        aluno_encontrado = self.procurar_aluno(codigo)
        if aluno_encontrado == None:
            print(f"Erro: não existe nenhum aluno com o código '{codigo}'.")
            print()
            return

        print()
        print(f"Código: {aluno_encontrado.get_codigo_aluno()}")
        print(f"Nome: {aluno_encontrado.get_nome()} | Turma: {aluno_encontrado.get_turma()}")
        print()
        print(f"{'ATIVIDADE':<38} {'ESTADO':<14} {'NOTA':<8} {'TEMPO (min)'}")

        for at in self.lista_atividades:
            resultado_encontrado = None
            for r in self.lista_resultados:
                if r.get_codigo_aluno() == aluno_encontrado.get_codigo_aluno() and r.get_codigo_atividade() == at.get_codigo_atividade():
                    resultado_encontrado = r
                    break

            if resultado_encontrado == None:
                estado_texto = "não iniciada"
                nota_texto = "-"
                tempo_texto = "-"
            else:
                estado_texto = resultado_encontrado.get_estado()
                if resultado_encontrado.get_classificacao() == None:
                    nota_texto = "-"
                else:
                    nota_texto = f"{resultado_encontrado.get_classificacao():.2f}"
                tempo_texto = f"{resultado_encontrado.get_tempo_gasto_min():.2f}"

            atividade_texto = f"{at.get_codigo_atividade()} {at.get_titulo()}"
            print(f"{atividade_texto:<38} {estado_texto:<14} {nota_texto:<8} {tempo_texto}")

        ind = self.calcular_indicadores(aluno_encontrado.get_codigo_aluno())

        print()
        print("INDICADORES")
        if ind["taxa_conclusao"] == None:
            print("Taxa de conclusão: sem dados")
        else:
            print(f"Taxa de conclusão: {ind['taxa_conclusao']:.2f}%")

        if ind["classificacao_media"] == None:
            print("Classificação média: sem dados")
        else:
            print(f"Classificação média: {ind['classificacao_media']:.2f} (0 a 100)")

        print(f"Tempo total de participação: {ind['tempo_total']:.2f} min")
        print()
        print("- significa sem classificação ou sem registo de tempo.")
        input("Prima Enter para voltar ao menu principal: ")

    #
    # RF4 - Comparar indicadores entre dois alunos
    #

    def comparar_alunos(self):
        print()
        print("COMPARAR INDICADORES ENTRE DOIS ALUNOS")
        print()

        cod1 = input("Introduza o código do primeiro aluno (ou 0 para voltar): ")
        if cod1.strip() == "0":
            return
        aluno1 = self.procurar_aluno(cod1)
        if aluno1 == None:
            print(f"Erro: não existe nenhum aluno com o código '{cod1}'.")
            print()
            return

        cod2 = input("Introduza o código do segundo aluno (ou 0 para voltar): ")
        if cod2.strip() == "0":
            return
        aluno2 = self.procurar_aluno(cod2)
        if aluno2 == None:
            print(f"Erro: não existe nenhum aluno com o código '{cod2}'.")
            print()
            return

        if aluno1.get_codigo_aluno() == aluno2.get_codigo_aluno():
            print("Erro: tem de selecionar dois alunos distintos para comparar.")
            print()
            return

        ind1 = self.calcular_indicadores(aluno1.get_codigo_aluno())
        ind2 = self.calcular_indicadores(aluno2.get_codigo_aluno())

        if ind1["taxa_conclusao"] == None:
            t1 = "sem dados"
        else:
            t1 = f"{ind1['taxa_conclusao']:.2f}%"
        if ind2["taxa_conclusao"] == None:
            t2 = "sem dados"
        else:
            t2 = f"{ind2['taxa_conclusao']:.2f}%"

        if ind1["classificacao_media"] == None:
            m1 = "sem dados"
        else:
            m1 = f"{ind1['classificacao_media']:.2f}"
        if ind2["classificacao_media"] == None:
            m2 = "sem dados"
        else:
            m2 = f"{ind2['classificacao_media']:.2f}"

        tempo1 = f"{ind1['tempo_total']:.2f} min"
        tempo2 = f"{ind2['tempo_total']:.2f} min"

        v1 = ind1["taxa_conclusao"]
        v2 = ind2["taxa_conclusao"]
        if v1 == None or v2 == None:
            res_taxa = "não comparável (sem dados)"
        elif v1 > v2:
            res_taxa = f"Maior: {aluno1.get_codigo_aluno()}"
        elif v2 > v1:
            res_taxa = f"Maior: {aluno2.get_codigo_aluno()}"
        else:
            res_taxa = "Igualdade"

        v1 = ind1["classificacao_media"]
        v2 = ind2["classificacao_media"]
        if v1 == None or v2 == None:
            res_media = "não comparável (sem dados)"
        elif v1 > v2:
            res_media = f"Maior: {aluno1.get_codigo_aluno()}"
        elif v2 > v1:
            res_media = f"Maior: {aluno2.get_codigo_aluno()}"
        else:
            res_media = "Igualdade"

        v1 = ind1["tempo_total"]
        v2 = ind2["tempo_total"]
        if v1 > v2:
            res_tempo = f"Maior: {aluno1.get_codigo_aluno()}"
        elif v2 > v1:
            res_tempo = f"Maior: {aluno2.get_codigo_aluno()}"
        else:
            res_tempo = "Igualdade"

        print()
        print(f"Aluno 1: {aluno1.get_codigo_aluno()} - {aluno1.get_nome()} ({aluno1.get_turma()})")
        print(f"Aluno 2: {aluno2.get_codigo_aluno()} - {aluno2.get_nome()} ({aluno2.get_turma()})")
        print()
        print(f"{'INDICADOR':<24} {aluno1.get_codigo_aluno():<14} {aluno2.get_codigo_aluno():<14} {'COMPARAÇÃO'}")
        print(f"{'Taxa de conclusão':<24} {t1:<14} {t2:<14} {res_taxa}")
        print(f"{'Classificação média':<24} {m1:<14} {m2:<14} {res_media}")
        print(f"{'Tempo total':<24} {tempo1:<14} {tempo2:<14} {res_tempo}")
        print()
        input("Prima Enter para voltar ao menu principal: ")


    #
    # Funções para ajudar nas Metas
    #

    # Procurar uma meta pelo código 
    # Devolve o objeto Meta se encontrar, ou None se não existir

    def procurar_meta(self, codigo_meta):
        codigo_procurado = str(codigo_meta).strip().upper()
        for m in self.lista_metas:
            if m.get_codigo_meta().upper() == codigo_procurado:
                return m
        return None

    # Printa a tabela das metas existentes
    # Reutilizado em listar_metas(), editar_meta(), apagar_meta() e visualizar_alunos_que_cumpriram_meta()

    def mostrar_tabela_metas(self):
        print(f"{'CÓDIGO':<8} {'NOME':<25} {'CONDIÇÃO'}")
        for m in self.lista_metas:
            print(m)

    # Pede e valida um dos três indicadores permitidos através de um submenu numérico
    # Devolve o nome interno do indicador ou None se o utilizador escolher voltar atrás (0)

    def ler_indicador_valido(self):
        indicadores_validos = ["taxa_conclusao", "classificacao_media", "tempo_total"]
        while True:
            print()
            print("Indicadores permitidos:")
            print("1 - Taxa de conclusão")
            print("2 - Classificação média")
            print("3 - Tempo Total")
            print("0 - Voltar atrás")
            print()

            try:
                opcao = int(input("Introduza a sua opção: "))
            except ValueError:
                print("Erro: a opção tem que ser um número.")
                continue

            if opcao == 0:
                return None
            elif opcao >= 1 and opcao <= len(indicadores_validos):
                return indicadores_validos[opcao - 1]
            else:
                print("Opção inválida. Escolha uma opção da lista.")

    # Pede e valida uma das cinco relações permitidas através de um submenu numérico
    # Devolve o símbolo da relação ou None se o utilizador escolher voltar atrás (0)

    def ler_relacao_valida(self):
        relacoes_validas = [">", "<", "==", ">=", "<="]
        while True:
            print()
            print("Relações permitidas:")
            for i in range(len(relacoes_validas)):
                print(f"{i + 1} - {relacoes_validas[i]}")
            print("0 - Voltar atrás")
            print()

            try:
                opcao = int(input("Introduza a sua opção: "))
            except ValueError:
                print("Erro: a opção tem que ser um número.")
                continue

            if opcao == 0:
                return None
            elif opcao >= 1 and opcao <= len(relacoes_validas):
                return relacoes_validas[opcao - 1]
            else:
                print("Opção inválida. Escolha uma opção da lista.")

    # Pede e valida o valor objetivo de acordo com as regras do indicador escolhido

    def ler_valor_objetivo_valido(self, indicador):
        while True:
            try:
                valor = float(input("Valor objetivo: "))
            except ValueError:
                print("Erro: o valor objetivo tem que ser um número.")
                continue

            # Para taxa_conclusao e classificacao_media o valor tem que estar entre 0 e 100
            if indicador == "taxa_conclusao" or indicador == "classificacao_media":
                if valor < 0 or valor > 100:
                    print("Erro: para este indicador o valor objetivo deve estar entre 0 e 100.")
                    continue
            # Para tempo_total o valor deve ser não negativo (>= 0)
            elif indicador == "tempo_total":
                if valor < 0:
                    print("Erro: para tempo_total o valor objetivo não pode ser negativo.")
                    continue

            return valor

    #
    # RF5 - Criar meta de aprendizagem
    #

    def criar_meta(self):
        print()
        print("CRIAR META DE APRENDIZAGEM")
        print()

        while True:
            codigo = input("Código (ou 0 para cancelar): ").strip()
            if codigo == "0":
                print("Criação de meta cancelada.")
                print()
                return
            if codigo == "":
                print("Erro: o código da meta não pode estar vazio.")
                continue
            if self.procurar_meta(codigo) != None:
                print(f"Erro: já existe uma meta com o código '{codigo}'.")
                continue
            break

        while True:
            nome = input("Nome: ").strip()
            if nome == "":
                print("Erro: o nome da meta não pode estar vazio.")
                continue
            break

        while True:
            indicador = self.ler_indicador_valido()
            if indicador == None:
                print("Criação de meta cancelada.")
                print()
                return

            relacao = self.ler_relacao_valida()
            if relacao == None:
                continue
            break

        valor_objetivo = self.ler_valor_objetivo_valido(indicador)

        # Cria o objeto Meta e acrescenta-o ao fim da lista (mantém ordem da criação)

        nova_meta = meta.Meta(codigo, nome, indicador, valor_objetivo, relacao)
        self.lista_metas.append(nova_meta)

        print()
        print("Meta criada com sucesso.")
        print(nova_meta)
        print()
        input("Prima Enter para voltar ao menu principal: ")

    #
    # RF6 - Listar metas - pela ordem de criação
    #

    def listar_metas(self):
        print()
        print("LISTAR METAS")
        print()

        if len(self.lista_metas) == 0:
            print("Não existem metas criadas.")
        else:
            self.mostrar_tabela_metas()
            print()
            print(f"Total de metas: {len(self.lista_metas)}")
        print()
        input("Prima Enter para voltar ao menu principal: ")

    #
    # RF7 - Editar meta (mantendo o código inalterado)
    #

    def editar_meta(self):
        print()
        print("EDITAR META")
        print()

        if len(self.lista_metas) == 0:
            print("Não existem metas para editar.")
            print()
            return

        self.mostrar_tabela_metas()
        print()

        codigo = input("Introduza o código da meta a editar (ou 0 para voltar): ")
        if codigo.strip() == "0":
            return

        meta_encontrada = self.procurar_meta(codigo)
        if meta_encontrada == None:
            print(f"Erro: não existe nenhuma meta com o código '{codigo}'.")
            print()
            return

        sair_edicao = False
        while sair_edicao == False:
            print()
            print(f"EDITAR META: {meta_encontrada}")
            print()
            print("1  Alterar nome")
            print("2  Alterar indicador")
            print("3  Alterar relação")
            print("4  Alterar valor objetivo")
            print("0  Voltar ao menu principal")
            print()

            try:
                opcao = int(input("Escolha o campo a alterar: "))
            except ValueError:
                print("A opção tem que ser um número.")
                continue

            if opcao == 1:
                # Valida que o novo nome não está vazio e altera usando um setter
                while True:
                    novo_nome = input("Novo nome: ").strip()
                    if novo_nome == "":
                        print("Erro: o nome da meta não pode estar vazio.")
                        continue
                    break
                meta_encontrada.set_nome(novo_nome)
                print("Nome alterado com sucesso.")

            elif opcao == 2:
                novo_indicador = self.ler_indicador_valido()
                if novo_indicador == None:
                    continue
                meta_encontrada.set_indicador(novo_indicador)

                valor_atual = meta_encontrada.get_valor_objetivo()
                if (novo_indicador == "taxa_conclusao" or novo_indicador == "classificacao_media") and valor_atual > 100:
                    print(f"O valor objetivo atual ({valor_atual:.2f}) não é válido para {novo_indicador} (0 a 100).")
                    novo_valor = self.ler_valor_objetivo_valido(novo_indicador)
                    meta_encontrada.set_valor_objetivo(novo_valor)
                print("Indicador alterado com sucesso.")

            elif opcao == 3:
                nova_relacao = self.ler_relacao_valida()
                if nova_relacao == None:
                    continue
                meta_encontrada.set_relacao(nova_relacao)
                print("Relação alterada com sucesso.")

            elif opcao == 4:
                novo_valor = self.ler_valor_objetivo_valido(meta_encontrada.get_indicador())
                meta_encontrada.set_valor_objetivo(novo_valor)
                print("Valor objetivo alterado com sucesso.")

            elif opcao == 0:
                sair_edicao = True
            else:
                print("Opção inválida.")

    #
    # RF8 - Apagar meta e apresentar a lista das restantes
    #

    def apagar_meta(self):
        print()
        print("APAGAR META")
        print()

        if len(self.lista_metas) == 0:
            print("Não existem metas para apagar.")
            print()
            return

        self.mostrar_tabela_metas()
        print()

        codigo = input("Introduza o código da meta a apagar (ou 0 para voltar): ")
        if codigo.strip() == "0":
            return

        meta_encontrada = self.procurar_meta(codigo)
        if meta_encontrada == None:
            print(f"Erro: não existe nenhuma meta com o código '{codigo}'.")
            print()
            return

        # Remove a Meta da lista
        self.lista_metas.remove(meta_encontrada)
        print()
        print(f"Meta '{meta_encontrada.get_codigo_meta()}' apagada com sucesso.")
        print()
        print("Metas restantes:")
        if len(self.lista_metas) == 0:
            print("Não existem metas restantes.")
        else:
            self.mostrar_tabela_metas()
        print()
        input("Prima Enter para voltar ao menu principal: ")

    #
    # RF9 - Visualizar alunos que cumprem uma meta
    #

    def visualizar_alunos_cumprem_meta(self):
        print()
        print("VISUALIZAR ALUNOS QUE CUMPREM UMA META")
        print()

        if len(self.lista_metas) == 0:
            print("Não existem metas criadas.")
            print()
            return

        self.mostrar_tabela_metas()
        print()

        codigo = input("Introduza o código da meta (ou 0 para voltar): ")
        if codigo.strip() == "0":
            return

        meta_encontrada = self.procurar_meta(codigo)
        if meta_encontrada == None:
            print(f"Erro: não existe nenhuma meta com o código '{codigo}'.")
            print()
            return

        indicador = meta_encontrada.get_indicador()
        unidade = meta_encontrada.get_unidade()

        alunos_ordenados = self.ordenar_alunos_por_nome(self.lista_alunos)
        # Duas listas paralelas em que uma guarda os alunos que cumprem e a outra o respetivo valor
        alunos_cumprem = []
        valores_cumprem = []
        sem_dados = 0

        # Avalia cada aluno reutilizando a função calcular_indicadores()
        for a in alunos_ordenados:
            ind = self.calcular_indicadores(a.get_codigo_aluno())
            valor = ind[indicador]

            if valor == None:
                sem_dados = sem_dados + 1
            else:
                if meta_encontrada.cumprida(valor) == True:
                    alunos_cumprem.append(a)
                    valores_cumprem.append(valor)

        print()
        print(f"ALUNOS QUE CUMPREM A META {meta_encontrada.get_codigo_meta()} - {meta_encontrada.get_nome()}")
        print(f"Condição: {indicador} {meta_encontrada.get_relacao()} {meta_encontrada.get_valor_objetivo():.2f} {unidade}")
        print()

        # Apresenta a lista de alunos que cumprem ou informa se nenhum cumprir
        if len(alunos_cumprem) == 0:
            print("Nenhum aluno cumpre esta meta.")
        else:
            print(f"{'CÓDIGO':<8} {'NOME':<22} {'TURMA':<8} {indicador.upper()}")
            for i in range(len(alunos_cumprem)):
                a = alunos_cumprem[i]
                v = valores_cumprem[i]
                print(f"{a.get_codigo_aluno():<8} {a.get_nome():<22} {a.get_turma():<8} {v:.2f} {unidade}")

        print()
        print(f"Total de alunos que cumprem: {len(alunos_cumprem)}")
        print(f"Alunos sem dados no indicador: {sem_dados}")
        print()
        input("Prima Enter para voltar ao menu principal: ")