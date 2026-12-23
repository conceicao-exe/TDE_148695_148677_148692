import gestor


class Main:
    def __init__(self):
        self.gestor = gestor.Gestor()

    def mostrar_menu(self):
        print()
        print("ACOMPANHAMENTO DA APRENDIZAGEM DIGITAL")
        print()
        print("1  Carregar datasets")
        print("2  Listar alunos")
        print("3  Consultar indicadores de um aluno")
        print("4  Comparar indicadores entre dois alunos")
        print("5  Criar meta de aprendizagem")
        print("6  Listar metas")
        print("7  Editar meta")
        print("8  Apagar meta")
        print("9  Visualizar alunos que cumprem uma meta")
        print("0  Sair")
        print()

    # Impede consultas e comparações antes de carregar os datasets
    def verificar_dados_carregados(self):
        if self.gestor.get_dados_carregados() == False:
            print()
            print("Atenção: ainda não foram carregados os datasets.")
            print("Escolha primeiro a opção 1 (Carregar datasets) para carregar os dados.")
            print()
            return False
        return True

    # O ciclo mantém-se até o utilizador escolher Sair
    def executar(self):
        sair = False

        while sair == False:
            self.mostrar_menu()

            try:
                opcao = int(input("Escolha uma opção: "))
            except ValueError:
                print("A opção tem que ser um número.")
                continue

            if opcao == 1:
                self.gestor.carregar_datasets()

            elif opcao == 2:
                if self.verificar_dados_carregados() == True:
                    self.gestor.listar_alunos()

            elif opcao == 3:
                if self.verificar_dados_carregados() == True:
                    self.gestor.consultar_aluno()

            elif opcao == 4:
                if self.verificar_dados_carregados() == True:
                    self.gestor.comparar_alunos()

            elif opcao == 5:
                self.gestor.criar_meta()

            elif opcao == 6:
                self.gestor.listar_metas()

            elif opcao == 7:
                self.gestor.editar_meta()

            elif opcao == 8:
                self.gestor.apagar_meta()

            elif opcao == 9:
                if self.verificar_dados_carregados() == True:
                    self.gestor.visualizar_alunos_cumprem_meta()

            elif opcao == 0:
                print()
                print("Até breve!")
                print()
                sair = True

            else:
                print("Opção inválida.")


def main():
    programa = Main()
    programa.executar()


if __name__ == "__main__":
    main()