print("calculo de imc")

peso = float(input("Ingresa tu peso en kg: "))
altura = float(input("Ingresa tu altura en metros: "))

imc = peso / (altura * altura)

print("\nResultados:")
print("Peso:", peso, "kg")
print("Altura:", altura, "m")
print("Tu IMC es:", imc)