#tentativa 34.
# -------------------------------------------
# Programa: Vacinação Infantil
# Autor: Cleibeson Silva
# Descrição: Este programa verifica a idade da criança
# e orienta se ela precisa ser levada ao posto de saúde
# ou se já tomou a vacina contra a gripe.
# -------------------------------------------
#while true vai ajudar a criar uma corda infinita,vai ficar rodando até chegar na parte do breack
while True:
    #solicita a idade da criança ao usuario, usei o \n pra ficar mais bonito visualmente já que pula uma linha antes da mensagem.
    idade = int(input("\ninforme a idade da criança: "))
    #se a idade for menor que cinco, irá mostrar a orientação que deve seguir.
    if idade < 5 :
        print(" por favor, leve a criança para o posto mais proximo de sua casa.")
    else :
        #caso a idade for maior que 5, pergunta se a criança ja tomou vacina.
        resposta = input("Ela já tomou a vacina contra a gripe?")
#mais um if para colocar mais uma condição
        if resposta == "sim" :
            print("que bom! a criança está protegida contra a gripe")
        else :
            print("é importante que voce leve a criança para tomar a vacina contra a gripe")
#vou colocar uma variavel para que eu possa repetir o codigo para ver se quer consultar outra criança
    repetir = input("\ndeseja verificar outra criança? (s/n) ")
    #se a resposta for "n", o loop vai ser parado
    if repetir == "n" :
        print("\nprograma encerrado. cuide bem da saudé das crianças!!")
        break