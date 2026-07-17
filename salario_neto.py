print("calclo de salario neto")

salario_bruto = float(input("Ingresa tu salario bruto: "))
porcentaje_impuestos = float(input("Ingresa el porcentaje de impuestos: "))
deducciones = float(input("Ingresa las otras deducciones: "))

descuento_impuesto = salario_bruto * (porcentaje_impuestos / 100)
salario_neto = salario_bruto - descuento_impuesto - deducciones

print("\nDesglose:")
print("Salario bruto: $", salario_bruto)
print("Impuestos: $", descuento_impuesto)
print("Deducciones: $", deducciones)
print("Salario neto: $", salario_neto)