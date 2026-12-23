# Classe que representa uma meta de aprendizagem definida pelo utilizador
class Meta:
    # Construtor da classe: inicializa os atributos do objeto Meta
    def __init__(self, codigo_meta, nome, indicador, valor_objetivo, relacao):
        # Código único da meta (não muda depois de criado)
        self.codigo_meta = str(codigo_meta)
        # Nome descritivo da meta
        self.nome = str(nome)
        # Indicador alvo: "taxa_conclusao", "classificacao_media" ou "tempo_total"
        self.indicador = str(indicador)
        # Valor objetivo guardado em float para manter precisão nas comparações
        self.valor_objetivo = float(valor_objetivo)
        # Relação de comparação: ">", "<", "==", ">=" ou "<="
        self.relacao = str(relacao)

    def get_codigo_meta(self):
        return self.codigo_meta

    def get_nome(self):
        return self.nome

    def get_indicador(self):
        return self.indicador

    def get_valor_objetivo(self):
        return self.valor_objetivo

    def get_relacao(self):
        return self.relacao

    def set_nome(self, novo_nome):
        self.nome = str(novo_nome)

    def set_indicador(self, novo_indicador):
        self.indicador = str(novo_indicador)

    def set_valor_objetivo(self, novo_valor):
        self.valor_objetivo = float(novo_valor)

    def set_relacao(self, nova_relacao):
        self.relacao = str(nova_relacao)

    # Devolve a unidade correspondente ao indicador da meta
    def get_unidade(self):
        if self.indicador == "taxa_conclusao":
            return "%"
        elif self.indicador == "classificacao_media":
            return "(0 a 100)"
        elif self.indicador == "tempo_total":
            return "min"
        else:
            return ""

    # Verifica se um valor cumpre a condição da meta
    # True se cumprir, False se não cumprir (sem arredondar antes)
    def cumprida(self, valor):
        # Se o valor for None (sem dados), devolve False por segurança
        if valor == None:
            return False

        # Aplica o operador guardado em self.relacao
        if self.relacao == ">":
            return valor > self.valor_objetivo
        elif self.relacao == "<":
            return valor < self.valor_objetivo
        elif self.relacao == "==":
            return valor == self.valor_objetivo
        elif self.relacao == ">=":
            return valor >= self.valor_objetivo
        elif self.relacao == "<=":
            return valor <= self.valor_objetivo
        else:
            return False

    def __str__(self):
        unidade = self.get_unidade()
        return f"{self.codigo_meta:<8} {self.nome:<25} {self.indicador} {self.relacao} {self.valor_objetivo:.2f} {unidade}"