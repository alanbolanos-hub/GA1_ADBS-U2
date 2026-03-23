#EJ13 ADBS
nombremio= "Alan Bolaños o ADBS"
print("Ej13 ", nombremio)

nombre = "Alan Bolaños"
esEmpleadoFijo = True
salarioBase = 3500.00
bonoProductividad = 500.00
impuesto = 0.12

salarioBruto = salarioBase + bonoProductividad

descuento = salarioBruto * impuesto

salarioNeto = salarioBruto - descuento

print("Nombre del empleado: ", nombre)
print("¿Empleado fijo?: ", esEmpleadoFijo)
print("Salario base: ", salarioBase)
print("Bono de Productividad: ", bonoProductividad)
print("Salario Bruto: ", salarioBruto)
print("Descuento por impuesto: ", descuento)
print("Salario neto: ", salarioNeto)