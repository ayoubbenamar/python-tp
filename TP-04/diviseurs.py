n = int(input("Saisir un nombre : "))

compteur = 0

print("Les diviseurs sont :")

for i in range(1, n + 1):
    if n % i == 0:
        print(i)
        compteur = compteur + 1

if compteur == 2:
    print(n, "est un nombre premier")
else:
    print(n, "n'est pas un nombre premier")