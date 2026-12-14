#lista de simbolos permitidos
LISTA_SIMBOLOS = ['+', '-', '*', '/', ':', '=', ';', ',', '(', ')', '<', '>', '.']

#lista de palavras reservadas
LISTA_RESERVADOS = [
    "PROGRAM", "WRITELN", "WRITE", "WHERE", "WHILE",
    "READLN", "READ", "REPEAT", "RANDOM",
    "CLEAR", "CRESC", "DELAY", "BEGIN", "END", "EXIT",
    "HALT", "HI", "GOTOXY", "GOTO", "GETTIME",
    "IF", "INLINE", "KEYPRESSED", "LENGTH", "LO", "UNTIL",
    "PARAMCOUNT", "PARAMSTR", "SIZEOF",
    "MAXAVAIL", "MEAAVIL", "MOVE",
    "FREEMEM", "FILLCHAR", "FOR",
    "VAR", "INTEGER", "REAL", "BOOLEAN"
]

#pega tipo do caractere
def pega_indicador(char):
    if char.isalpha():
        return 0  #letra
    elif char.isdigit():
        return 1  #digito
    elif char in LISTA_SIMBOLOS:
        return 2  #simbolo
    elif char.isspace():
        return 3  #espaco
    else:
        return 4  #invalido

#matriz de transicao do afd
TABELA_AUTOMATO = [
    [ 1,  2,  3,  0, -2],  #estado 0: inicial
    [ 1,  1, -1, -1, -2],  #estado 1: variavel
    [-2,  2, -1, -1, -2],  #estado 2: numero
    [-1, -1, -1, -1, -2]   #estado 3: simbolo isolado
]

#analisador lexico afd
def analisar_texto_afd(texto):
    estado_atual = 0
    memoria_palavra = ""
    tokens = []
    i = 0
    num_linha = 1

    while i < len(texto):
        char = texto[i]

        indicador = pega_indicador(char)
        proximo_estado = TABELA_AUTOMATO[estado_atual][indicador]

        #transicao valida
        if proximo_estado > 0:
            memoria_palavra += char
            estado_atual = proximo_estado
            i += 1

        #ignora espaco no inicio e trata quebra de linha
        elif proximo_estado == 0 and estado_atual == 0:
            if char == '\n':
                num_linha += 1
            i += 1

        #fim de token / erro
        else:
            if memoria_palavra:
                if estado_atual == 1:
                    tipo = "Palavra Reservada" if memoria_palavra.upper() in LISTA_RESERVADOS else "Variável/Identificador"
                elif estado_atual == 2:
                    tipo = "Número"
                elif estado_atual == 3:
                    tipo = "Símbolo"
                else:
                    tipo = "Erro Léxico"
                
                tokens.append((memoria_palavra, num_linha, tipo))
                memoria_palavra = ""
                estado_atual = 0

            #avanca erro invalido
            if proximo_estado == -2 and not memoria_palavra:
                if char == '\n':
                    num_linha += 1
                tokens.append((char, num_linha, "Caractere Inválido"))
                i += 1

    #ultimo token do arquivo
    if memoria_palavra:
        if estado_atual == 1:
            tipo = "Palavra Reservada" if memoria_palavra.upper() in LISTA_RESERVADOS else "Variável/Identificador"
        elif estado_atual == 2:
            tipo = "Número"
        elif estado_atual == 3:
            tipo = "Símbolo"
        else:
            tipo = "Erro Léxico"
        tokens.append((memoria_palavra, num_linha, tipo))

    return tokens