# Guarda os dados de cada atividade - codigo_atividade, titulo, tema, tipo e duracao_prevista_min (float).

# Classe que representa uma atividade educativa (quiz, exercicio, video ou leitura)
class Atividade:
    def __init__(self, codigo_atividade, titulo, tema, tipo, duracao_prevista_min):
        # Guarda os campos de texto da atividade
        self.codigo_atividade = str(codigo_atividade)
        self.titulo = str(titulo)
        self.tema = str(tema)
        self.tipo = str(tipo)
        # Converter a duração prevista em minutos para float
        self.duracao_prevista_min = float(duracao_prevista_min)

    def get_codigo_atividade(self):
        return self.codigo_atividade

    def get_titulo(self):
        return self.titulo

    def get_tema(self):
        return self.tema

    def get_tipo(self):
        return self.tipo

    def get_duracao_prevista_min(self):
        return self.duracao_prevista_min

    def set_codigo_atividade(self, novo_codigo):
        self.codigo_atividade = str(novo_codigo)

    def set_titulo(self, novo_titulo):
        self.titulo = str(novo_titulo)

    def set_tema(self, novo_tema):
        self.tema = str(novo_tema)

    def set_tipo(self, novo_tipo):
        self.tipo = str(novo_tipo)

    def set_duracao_prevista_min(self, nova_duracao):
        self.duracao_prevista_min = float(nova_duracao)

    def __str__(self):
        return f"{self.codigo_atividade} | {self.titulo} ({self.tipo}) - {self.tema} | {self.duracao_prevista_min:.2f} min"