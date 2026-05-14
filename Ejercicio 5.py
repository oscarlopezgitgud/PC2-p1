# Oscar intro a python
# Datos
salario_diario = 500
dias_trabajados = 22

# Calculo del salario bruto
salario_bruto = salario_diario * dias_trabajados

# Descuentos
descuentos_seguro = salario_bruto * 0.10
descuentos_ahorro = salario_bruto * 0.05

# Salario neto
salario_neto = salario_bruto - (descuentos_seguro + descuentos_ahorro)

print("Salario bruto:", salario_bruto)
print("Descuento por seguro:", descuentos_seguro)
print("Descuento por ahorro:", descuentos_ahorro)
print("Salario neto:", salario_neto)


