import time
velocidade = int(input("Quantos km estavas no radar?"))

if velocidade > 80:
    calculo = (velocidade - 80)
    dinheiro = calculo * 2
    multa= dinheiro
    print()
    print("A calcular...")
    print()
    time.sleep(1.5)
    print(f"Estás muito acima do limite permitido \nA multa foi gerada no valor de {multa} €")

else:
    print()
    print("A calcular...")
    print()
    time.sleep(1.5)
    print("Dentro do Limite!","\nBoa Viagem!")