import random

nombre_secret = random.randint(1, 20)

nombre = int(input("Devinez le nombre : "))

while nombre != nombre_secret:

    if nombre > nombre_secret:
        print("Trop grand")

    else:
        print("Trop petit")

    nombre = int(input("Essayez encore : "))

print("Bravo ! Vous avez trouvé le nombre.")