matriz  = [[1,2,3],[5,6,7]]
x = "Parabéns, você encontrou o tesouro!"
mapa = [['','','','',''], ['','','','',''],['', x, '','',''],['','','','',''],['','','','','']]
mostra = mapa[2][1]
#print(mostra)

tentativas = 0
tesouro = mapa[2][1]

def mostraTesouro(informa_linha, informa_coluna):

    tentativa = mapa[informa_linha][informa_coluna]

    if informa_linha >= 0 and informa_linha < 5 and informa_coluna >= 0 and informa_coluna < 5:

        if informa_linha == 2 and informa_coluna == 1:
            print("Parabéns, você encontrou o tesouro!")
        else:
            if informa_linha == 0 or informa_linha == 1 or informa_linha == 3 or informa_linha == 4:
                print("Passou longe! Tente Novamente.")
            elif informa_linha == 2:
                if informa_coluna == 3 or informa_coluna == 4:
                    print ("Você está perto! Continue procurando!")
                elif informa_coluna == 0 or informa_coluna == 2:
                    print("Você está muito perto, continue procurando!")
            else:
                print("Você está perto, continue procurando!")

    return tentativa





print("O mapa do tesouro representa uma matriz de 5 linhas e 5 colunas. Escolha um número de 0 a 4 (incluso) para cada uma delas.")
informa_linha = (int(input("Informe a linha em que acredita que está o tesouro: ")))
informa_coluna = (int(input("Informe a coluna em que acredita que está o tesouro: ")))

mostraTesouro(informa_linha, informa_coluna)