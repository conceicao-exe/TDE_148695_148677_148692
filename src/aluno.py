# Guarda os dados de cada aluno - codigo_aluno, nome e turma

# Classe que representa um aluno na plataforma digital
class Aluno:
    def __init__(self, codigo_aluno, nome, turma):
        # Guarda o código único, o nome e a turma do aluno como texto
        self.codigo_aluno = str(codigo_aluno)
        self.nome = str(nome)
        self.turma = str(turma)

    def get_codigo_aluno(self):
        return self.codigo_aluno

    def get_nome(self):
        return self.nome

    def get_turma(self):
        return self.turma

    def set_codigo_aluno(self, novo_codigo):
        self.codigo_aluno = str(novo_codigo)

    def set_nome(self, novo_nome):
        self.nome = str(novo_nome)

    def set_turma(self, nova_turma):
        self.turma = str(nova_turma)

    def __str__(self):
        return f"{self.codigo_aluno:<8} {self.nome:<22} {self.turma}"