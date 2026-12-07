from habitacion import Habitacion

print("=== ESCAPE ROOM ===")
print("Te encuentras en una casa maldita, atrapado,debes escapar para sobrevivir.")

sala = Habitacion("Sala", "Un sillon viejo y un reloj que no deja de sonar pero esta detenido a las 3:15")
cocina = Habitacion("Cocina", "Una cocina con un extraño olor, hay un cuchillo en la mesa y un refrigerador que no abre")                  

sala.describir()
cocina.describir()
