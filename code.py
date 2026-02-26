print("Bienvenido a la calculadora de promedio de notas")
print("------------------------------------------------")
print("A continuación deberá digitar sus notas")
print("------------------------------------------------")

cantidad = 0

# Validar cuántas notas va a ingresar+
while cantidad <= 0:
    try:
        cantidad = int(input("¿Cuántas notas desea ingresar?: "))
        if cantidad <= 0:
            print("Error: Debe ingresar un número mayor que 0.")
    except ValueError:
        print("Error: Debe ingresar un número entero válido.")
        cantidad = 0

suma = 0

# Ciclo para pedir las notas
for i in range(1, cantidad + 1):
    nota = -1
    while nota < 0 or nota > 5:
        try:
            nota = float(input(f"Digite la nota {i}: "))
            if nota < 0 or nota > 5:
                print("Error: La nota debe estar entre 0 y 5.")
        except ValueError:
            print("Error: Debe ingresar un número válido.")
            nota = -1
    suma += nota

# Calcular promed
prom = suma / cantidad

if prom > 2.96:
    val = "Aprobó"
else:
    val = "No aprobó"

print(f"Su promedio de notas es: {prom:.2f}, eso quiere decir que {val} la materia")