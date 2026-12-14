#analisador sintatico
class AnalisadorSintatico:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0
        self.erros = []
        self.variaveis_declaradas = []

    #retorna token atual
    def token_atual(self):
        if self.pos < len(self.tokens):
            return self.tokens[self.pos]
        return None

    #compara e avanca token
    def consumir(self, valor_esperado=None, tipo_esperado=None):
        token = self.token_atual()
        if not token:
            self.erros.append(f"Erro Sintático [Fim do arquivo]: Esperado '{valor_esperado or tipo_esperado}'")
            return False

        lexema, linha, tipo = token

        valido = True
        if valor_esperado and lexema.upper() != valor_esperado.upper():
            valido = False
        if tipo_esperado and tipo != tipo_esperado:
            valido = False

        if valido:
            self.pos += 1
            return True
        else:
            esperado = valor_esperado if valor_esperado else tipo_esperado
            self.erros.append(f"Linha {linha}: Esperado '{esperado}', encontrou '{lexema}'")
            self.pos += 1
            return False

    #inicia analise
    def analisar(self):
        self.programa()
        return len(self.erros) == 0

    #regra: programa pascal
    def programa(self):
        token = self.token_atual()
        if token and token[0].upper() == "PROGRAM":
            self.consumir(valor_esperado="PROGRAM")
            self.consumir(tipo_esperado="Variável/Identificador")
            self.consumir(valor_esperado=";")

        self.bloco()
        self.consumir(valor_esperado=".")

    #regra: begin ... end
    def bloco(self):
        self.declaracoes()
        self.consumir(valor_esperado="BEGIN")
        self.lista_comandos()
        self.consumir(valor_esperado="END")

    def declaracoes(self):
        token = self.token_atual()

        if token and token[0].upper() == "VAR":
            self.consumir(valor_esperado="VAR")

            while True:
                token = self.token_atual()

                if not token or token[2] != "Variável/Identificador":
                    break

                self.declaracao_variavel()

    def declaracao_variavel(self):
        token_variavel = self.token_atual()
        nome_variavel = token_variavel[0]
        linha_variavel = token_variavel[1]

        self.consumir(tipo_esperado="Variável/Identificador")
        self.consumir(valor_esperado=":")

        token = self.token_atual()
        tipo_variavel = None

        if token and token[0].upper() in ["INTEGER", "REAL", "BOOLEAN"]:
            tipo_variavel = token[0].upper()
            self.pos += 1
        else:
            if token:
                self.erros.append(
                    f"Linha {token[1]}: Tipo de variável inválido '{token[0]}'"
                )
                self.pos += 1
            else:
                self.erros.append(
                    "Erro Sintático [Fim do arquivo]: Esperado um tipo de variável"
                )

        self.consumir(valor_esperado=";")

        if tipo_variavel:
            self.variaveis_declaradas.append(
                (nome_variavel, tipo_variavel, linha_variavel)
            )

    #regra: lista de comandos
    def lista_comandos(self):
        while True:
            token = self.token_atual()
            if not token or token[0].upper() in ["END", "."]:
                break
            self.comando()

    #regra: comandos individuais
    def comando(self):
        token = self.token_atual()
        if not token:
            return

        lexema, linha, tipo = token
        lexema_upper = lexema.upper()

        #atribuicao
        if tipo == "Variável/Identificador":
            self.consumir(tipo_esperado="Variável/Identificador")
            self.consumir(valor_esperado=":")
            self.consumir(valor_esperado="=")
            self.expressao()
            self.consumir(valor_esperado=";")

        #escrita/leitura
        elif lexema_upper in ["WRITELN", "WRITE", "READLN", "READ"]:
            self.consumir(valor_esperado=lexema)
            self.consumir(valor_esperado="(")
            self.expressao()
            self.consumir(valor_esperado=")")
            self.consumir(valor_esperado=";")

        #bloco interno
        elif lexema_upper == "BEGIN":
            self.bloco()

        else:
            self.erros.append(f"Linha {linha}: Comando inválido '{lexema}'")
            self.pos += 1

    #regra: expressoes simples
    def expressao(self):
        token = self.token_atual()
        if not token:
            return

        lexema, linha, tipo = token

        if tipo in ["Variável/Identificador", "Número"]:
            self.pos += 1
        elif lexema in ["(", ")"]:
            self.pos += 1
        else:
            self.erros.append(f"Linha {linha}: Expressão inválida perto de '{lexema}'")
            self.pos += 1