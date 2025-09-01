import random

NumeroSecreto = random.randint(1, 5)
cont=0

nome=str(input("digite seu nome: "))
peso=float(input("digite seu peso: "))
altura=float(input("digite sua altura: "))
especialidade=(("""
                1= física de particula
                2= físico termonuclear
                3= manutenção
                4= médico
                5= analista
                """))

while True:
    if NumeroSecreto==1:
        print("dirija-se a sala 525!")
    cont==1
    if cont>=5:
      break
  
    if NumeroSecreto < 1 or NumeroSecreto > 5:
      print("Numero fora do intervalo! tente entre 1 e 5.")
      continue # pule para a próxima tentativa sem contar com o erro  

    if NumeroSecreto==2:
      print("Dirija-se a sala de combustão")
      
    elif NumeroSecreto==3:
      print("Dirija-se a sala de repáros")
    
    else:
      print("Dirija-se a enfermaria!")
    break