
class AnalisadorSemantico:

    def __init__(self, tokens, variaveis_declaradas):
        self.tokens = tokens
        self.variaveis_declaradas = variaveis_declaradas
        self.erros = []

    def analisar(self):
        self.verificar_declaracoes()
        self.verificar_variaveis()
        self.verificar_atribuicoes()

        return len(self.erros) == 0

    def verificar_declaracoes(self):
        variaveis = []

        for nome, tipo, linha in self.variaveis_declaradas:

            if nome.upper() in variaveis:
                self.erros.append(
                    f"Linha {linha}: Variável '{nome}' já foi declarada"
                )
            else:
                variaveis.append(nome.upper())

    def buscar_variavel(self, nome):
        for nome_variavel, tipo_variavel, linha in self.variaveis_declaradas:

            if nome_variavel.upper() == nome.upper():
                return tipo_variavel

        return None

    def verificar_variaveis(self):
        for i, token in enumerate(self.tokens):

            lexema, linha, tipo = token

            if tipo == "Variável/Identificador":

                if i > 0 and self.tokens[i - 1][0].upper() == "PROGRAM":
                    continue

                if (
                    i + 2 < len(self.tokens)
                    and self.tokens[i + 1][0] == ":"
                    and self.tokens[i + 2][0].upper() in ["INTEGER", "REAL", "BOOLEAN"]
                ):
                    continue

                if not self.buscar_variavel(lexema):
                    self.erros.append(
                        f"Linha {linha}: Variável '{lexema}' não foi declarada"
                    )

    def verificar_atribuicoes(self):
        for i in range(len(self.tokens) - 4):

            lexema, linha, tipo = self.tokens[i]

            if (
                tipo == "Variável/Identificador"
                and self.tokens[i + 1][0] == ":"
                and self.tokens[i + 2][0] == "="
            ):

                tipo_variavel = self.buscar_variavel(lexema)

                token_valor = self.tokens[i + 3]
                valor, linha_valor, tipo_valor = token_valor

                tipo_atribuido = None

                if tipo_valor == "Número":
                    tipo_atribuido = "INTEGER"

                elif tipo_valor == "Variável/Identificador":
                    tipo_atribuido = self.buscar_variavel(valor)

                if tipo_variavel and tipo_atribuido:

                    if tipo_variavel == "INTEGER" and tipo_atribuido != "INTEGER":
                        self.erros.append(
                            f"Linha {linha}: Não é possível atribuir "
                            f"'{tipo_atribuido}' à variável INTEGER '{lexema}'"
                        )

                    elif tipo_variavel == "REAL" and tipo_atribuido not in ["INTEGER", "REAL"]:
                        self.erros.append(
                            f"Linha {linha}: Tipo incompatível na atribuição "
                            f"da variável '{lexema}'"
                        )

                    elif tipo_variavel == "BOOLEAN" and tipo_atribuido != "BOOLEAN":
                        self.erros.append(
                            f"Linha {linha}: Não é possível atribuir "
                            f"'{tipo_atribuido}' à variável BOOLEAN '{lexema}'"
                        )
