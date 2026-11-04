matriz  = [[1,2,3],[5,6,7]]
x = "Parabéns, você encontrou o tesouro!"
mapa = [['','','','',''], ['','','','',''],['', x, '','',''],['','','','',''],['','','','','']]
mostra = mapa[2][1]
#print(mostra)
tesouro = mapa[2][1]

def mostraTesouro(informa_linha, informa_coluna):

    tentativa = mapa[informa_linha][informa_coluna]
    if tentativa != tesouro:
        print("Opa! O tesouro não está aqui, continue procurando!")
    else:
        print(f"Parabéns! Você encontrou o tesouro!")
    return tentativa



informa_linha = (int(input("Informe a linha em que acredita que está o tesouro: ")))
informa_coluna = (int(input("Informe a coluna em que acredita que está o tesouro: ")))

mostraTesouro(informa_linha, informa_coluna)

