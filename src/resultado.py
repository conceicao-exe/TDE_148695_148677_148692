# Representa a participação de um aluno numa atividade. Quando não existe nota = None para distinguir de um 0.0

# Classe que representa o resultado de um aluno numa atividade
class Resultado:
    # Construtor da classe: inicializa os atributos do objeto Resultado
    def __init__(self, codigo_aluno, codigo_atividade, estado, classificacao, tempo_gasto_min):
        # Códigos que ligam este resultado ao aluno e à atividade respetivos
        self.codigo_aluno = str(codigo_aluno)
        self.codigo_atividade = str(codigo_atividade)
        # Estado da atividade - ("em_curso" ou "concluida")
        self.estado = str(estado)

        # Se não houver classificação, guarda None (distinto de zero)
        if classificacao == None or classificacao == "":
            self.classificacao = None
        else:
            # Se existir classificação, converte para float
            self.classificacao = float(classificacao)

        # Converte o tempo gasto em minutos para float
        self.tempo_gasto_min = float(tempo_gasto_min)

    def get_codigo_aluno(self):
        return self.codigo_aluno

    def get_codigo_atividade(self):
        return self.codigo_atividade

    def get_estado(self):
        return self.estado

    def get_classificacao(self):
        return self.classificacao

    def get_tempo_gasto_min(self):
        return self.tempo_gasto_min

    def set_codigo_aluno(self, novo_codigo_aluno):
        self.codigo_aluno = str(novo_codigo_aluno)

    def set_codigo_atividade(self, novo_codigo_atividade):
        self.codigo_atividade = str(novo_codigo_atividade)

    def set_estado(self, novo_estado):
        self.estado = str(novo_estado)

    def set_classificacao(self, nova_classificacao):
        if nova_classificacao == None or nova_classificacao == "":
            self.classificacao = None
        else:
            self.classificacao = float(nova_classificacao)

    def set_tempo_gasto_min(self, novo_tempo):
        self.tempo_gasto_min = float(novo_tempo)

    def __str__(self):
        # Se a classificação for None, mostra "-" em vez de um número
        if self.classificacao == None:
            texto_nota = "-"
        else:
            texto_nota = f"{self.classificacao:.2f}"
        return f"{self.codigo_aluno} | {self.codigo_atividade} | {self.estado} | Nota: {texto_nota} | Tempo: {self.tempo_gasto_min:.2f} min"