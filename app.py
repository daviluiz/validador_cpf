# Bem vindo á maquina de ingressos virtual!

# Solicita a idade do cliente
idade = int(input("Qual é a sua idade? "))

# Verifique a idade para filme adequado
if idade < 12:
    print("Recomendamos o filme 1")
elif idade >= 12 and idade < 18:
    print("Recomendamos o filme 2")
else:
    print("Recomendamos o filme 3")

# Verifique a disponibilidade de ingressos
qntd_ingressos_1 = 0
qntd_ingressos_2 = 0
qntd_ingressos_3 = 0
if qntd_ingressos_1 > 0 and qntd_ingressos_2 > 0 and qntd_ingressos_3 > 0:
    print("Ingressos de todos os filmes disponiveis")
elif qntd_ingressos_1 == 0 and qntd_ingressos_2 > 0 and qntd_ingressos_3 > 0:
    print("Ingressos disponiveis para filme 2 e 3")
elif qntd_ingressos_1 > 0 and qntd_ingressos_2 == 0 and qntd_ingressos_3 > 0:
    print("Ingressos disponiveis para filme 1 e 3")
elif qntd_ingressos_1 > 0 and qntd_ingressos_2 > 0 and qntd_ingressos_3 == 0:
    print("Ingressos disponiveis para filme 1 e 2")
elif qntd_ingressos_1 > 0 and qntd_ingressos_2 == 0 and qntd_ingressos_3 == 0:
    print("Ingressos disponiveis apenas para filme 1")
elif qntd_ingressos_1 == 0 and qntd_ingressos_2 > 0 and qntd_ingressos_3 == 0:
    print("Ingressos disponiveis apenas para filme 2")
elif qntd_ingressos_1 == 0 and qntd_ingressos_2 == 0 and qntd_ingressos_3 > 0:
    print("Ingressos disponiveis apenas para filme 3")
else:
    print("Desculpe. Nenhum ingresso disponivel")