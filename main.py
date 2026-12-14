from html import parser

from attrs import inspect

from codigo import analisar_texto_afd
from sintatico import AnalisadorSintatico

import sintatico
import inspect

print("Arquivo sintatico carregado:", sintatico.__file__)
print("Classe utilizada:", AnalisadorSintatico.__module__)
print("Atributo no construtor:",
      "variaveis_declaradas" in AnalisadorSintatico.__init__.__code__.co_names)

print("\n--- CONSTRUTOR CARREGADO ---")
print(inspect.getsource(AnalisadorSintatico.__init__))

#roda os dois analisadores
def processa_arquivo(caminho_arquivo):
    try:
        with open(caminho_arquivo, 'r', encoding='utf-8') as arquivo:
            conteudo = arquivo.read()

        #1. lexico
        tokens = analisar_texto_afd(conteudo)

        print(f"{'LEXEMA':<20} | {'LINHA':<7} | {'CLASSIFICAÇÃO LÉXICA'}")
        print("-" * 60)
        for lexema, linha, classificacao in tokens:
            print(f"{lexema:<20} | {linha:<7} | {classificacao}")
        print("=" * 60)

        #2. sintatico
        parser = AnalisadorSintatico(tokens)
        print("Atributos do objeto:", vars(parser))
        sucesso = parser.analisar()

        print("\n--- VARIAVEIS DECLARADAS ---")
        print(parser.variaveis_declaradas)

        print("\n--- ANALISE SINTATICA ---")
        if sucesso:
            print("Sintaxe Correta!")
        else:
            print(f"Erros de sintaxe ({len(parser.erros)}):")
            for erro in parser.erros:
                print(f"  * {erro}")

    except FileNotFoundError:
        print(f"Arquivo '{caminho_arquivo}' nao encontrado.")

if __name__ == "__main__":
    processa_arquivo("leitura.txt")