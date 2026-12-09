import random as r


p=r.randint(1,100)
tentativa=[]
while True:
    palpite=int(input("Digite uma palpite: "))
    tentativa.append(palpite)
    if palpite==p:
        print('Acertou!')
        print(f"Acertou em {len(tentativa)} tentativa(s).")
        print(f"Tentativas registadas={len(tentativa)}")
        break
    else :
        if palpite<p:
            print('Mais Alto!')
        else :
            print('Mais Baixo!')