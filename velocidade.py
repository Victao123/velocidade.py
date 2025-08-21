# Solicita a velocidade do carro ao usuário
velocidade = float(input("Digite a velocidade do carro em km/h: "))

# Verifica se ultrapassou o limite
if velocidade > 80:
    excesso = velocidade - 80
    multa = excesso * 20
    print("🚨 Você foi multado!")
    print(f"Valor da multa: R${multa:.2f}")
else:
    print("✅ Tudo certo! Você está dentro do limite de velocidade.")
