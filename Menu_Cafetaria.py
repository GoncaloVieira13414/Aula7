import time
escolha_bebida=""
print("Olá bem vindo ao nosso café!","Veja a nossa seguinte lista:")
print("----------------------------------------------------------------")
print("Café - 5€","\nCappuccino - 7€","\nChocolate - 6€","\nChá - 4€","\nBatido - 3","\nÁgua - 1")
print()
bebida = input("Introduza aqui o número da bebida:")

match bebida:
    case "cafe":

        print()
        print("E quantas chavenas vai querer?")
        chavenas= int(input("Introduza aqui:"))
        calculo_total= 5 * chavenas
        print()
        print("Ok, aguarde um momento, já trazemos o seu pedido!")
        time.sleep(2.5)

    case "cappuccino":

        print()
        print("E quantas chavenas vai querer?")
        chavenas = int(input("Introduza aqui:"))
        calculo_total = 7 * chavenas
        print()
        print("Ok, aguarde um momento, já trazemos o seu pedido!")
        time.sleep(2.5)

    case "chocolate":

        print()
        print("E quantas chavenas vai querer?")
        chavenas = int(input("Introduza aqui:"))
        calculo_total = 6 * chavenas
        print()
        print("Ok, aguarde um momento, já trazemos o seu pedido!")
        time.sleep(2.5)

    case "cha":

        print()
        print("E quantas chavenas vai querer?")
        chavenas = int(input("Introduza aqui:"))
        calculo_total = 4 * chavenas
        print()
        print("Ok, aguarde um momento, já trazemos o seu pedido!")
        time.sleep(2.5)

    case "batido":

        print()
        print("E quantas chavenas vai querer?")
        chavenas = int(input("Introduza aqui:"))
        calculo_total = 3 * chavenas
        print()
        print("Ok, aguarde um momento, já trazemos o seu pedido!")
        time.sleep(2.5)

    case "agua":

        print()
        print("E quantas chavenas vai querer?")
        chavenas = int(input("Introduza aqui:"))
        calculo_total = 1 * chavenas
        print()
        print("Ok, aguarde um momento, já trazemos o seu pedido!")
        time.sleep(2.5)

print("Vai querer uma segunda bebida? Escolha: (sim) ou (nao)")
escolha_1 = input("introduza aqui:")

if escolha_1 == "sim":
    print("Ok! Qual vai ser a segunda bebida que vai querer?")
    escolha_bebida= input("Introduza aqui:")

    match escolha_bebida:
        case "cafe":

            print()
            print("E quantas chavenas vai querer?")
            chavenas= int(input("Introduza aqui:"))
            calculo_2= 5 * chavenas
            print()
            print("Ok, aguarde um momento, já trazemos o seu pedido!")
            time.sleep(2.5)

        case "cappuccino":

            print()
            print("E quantas chavenas vai querer?")
            chavenas = int(input("Introduza aqui:"))
            calculo_2 = 7 * chavenas
            print()
            print("Ok, aguarde um momento, já trazemos o seu pedido!")
            time.sleep(2.5)

        case "chocolate":

            print()
            print("E quantas chavenas vai querer?")
            chavenas = int(input("Introduza aqui:"))
            calculo_2 = 6 * chavenas
            print()
            print("Ok, aguarde um momento, já trazemos o seu pedido!")
            time.sleep(2.5)

        case "cha":

            print()
            print("E quantas chavenas vai querer?")
            chavenas = int(input("Introduza aqui:"))
            calculo_2 = 4 * chavenas
            print()
            print("Ok, aguarde um momento, já trazemos o seu pedido!")
            time.sleep(2.5)

        case "batido":

            print()
            print("E quantas chavenas vai querer?")
            chavenas = int(input("Introduza aqui:"))
            calculo_2 = 3 * chavenas
            print()
            print("Ok, aguarde um momento, já trazemos o seu pedido!")
            time.sleep(2.5)

        case "agua":

            print()
            print("E quantas chavenas vai querer?")
            chavenas = int(input("Introduza aqui:"))
            calculo_2 = 1 * chavenas
            print()
            print("Ok, aguarde um momento, já trazemos o seu pedido!")
            time.sleep(2.5)

    print("Sem problemas! Já lhe trago o seu pedido!")
    print()
    print(f"Aqui está o/a {bebida} e o/a {escolha_bebida}")
    print("Quer que tragamos a sua conta? Introduza (sim) ou (não)")
    escolha=input("Introduza aqui:")

    if escolha == "sim":
        conta_total = calculo_total + calculo_2
        print("Ok! Já vamos trazer, aguarde um momento!")
        time.sleep(3)
        print()
        print("Aqui está a sua conta!")
        print()
        print(f"Bebida:{bebida} \nA pagar:{conta_total}")
        time.sleep(2)
        print("-----------------------------------------")
        print("Aqui está a máquina introduza o montante:")
        montante = int(input("Introduza o montante:"))
        print("Já está! Agradecemos a prefêrencia!")
        print("Volte sempre!")

    else:
        conta_total = calculo_total + calculo_2
        print("Ok, volto aqui em breve!")
        time.sleep(10)
        print("Ok! Já vamos trazer, aguarde um momento!")
        time.sleep(3)
        print()
        print("Aqui está a sua conta!")
        print("-----------------------------------------")
        print(f"Bebida 1:{bebida} \nBebida 2:{escolha_bebida} \nA pagar:{calculo_total}")
        print()
        print("Aqui está a máquina introduza o montante:")
        montante = int(input("Introduza o montante:"))
        print("Já está! Agradecemos a prefêrencia!")
        print("Volte sempre!")

else:
    print("Sem problemas! Já lhe trago o seu pedido!")
    print()
    print(f"Aqui está o/a {bebida} e o/a {escolha_bebida}")
    print("Quer que tragamos a sua conta? Introduza (sim) ou (não)")
    escolha=input("Introduza aqui:")

    if escolha == "sim":
        print("Ok! Já vamos trazer, aguarde um momento!")
        time.sleep(3)
        print()
        print("Aqui está a sua conta!")
        print()
        print(f"Bebida:{bebida} \nA pagar:{calculo_total}")
        time.sleep(2)
        print("-----------------------------------------")
        print("Aqui está a máquina introduza o montante:")
        montante = int(input("Introduza o montante:"))
        print("Já está! Agradecemos a prefêrencia!")
        print("Volte sempre!")

    else:
        print("Ok, volto aqui em breve!")
        time.sleep(10)
        print("Ok! Já vamos trazer, aguarde um momento!")
        time.sleep(3)
        print()
        print("Aqui está a sua conta!")
        print("-----------------------------------------")
        print(f"Bebida:{bebida} \nA pagar:{calculo_total}")
        print()
        print("Aqui está a máquina introduza o montante:")
        montante = int(input("Introduza o montante:"))
        print("Já está! Agradecemos a prefêrencia!")
        print("Volte sempre!")
