actividad = input("Ingrese la actividad (dormir/sentado): ")
tiempo = float(input("Ingrese el tiempo en minutos: "))

if actividad.lower() == "dormir":
    calorias = 1.08 * tiempo
elif actividad.lower() == "sentado":
    calorias = 1.66 * tiempo
else:
    calorias = None

if calorias is not None:
    print(f"Calorías consumidas: {calorias}")
else:
    print("Actividad no válida")