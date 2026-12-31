n = int(input("Saisir un nombre : "))

somme = 0
factorielle = 1

for i in range(1, n + 1):
    somme = somme + i
    factorielle = factorielle * i

print("Somme =", somme)
print("Factorielle =", factorielle)