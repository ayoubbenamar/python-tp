a = int(input("Saisir le premier nombre : "))
b = int(input("Saisir le deuxième nombre : "))
o = input("Saisir un opérateur (+, -, *, /) : ")

if o == "+":
    print("Le résultat est :", a + b)
elif o == "-":
    print("Le résultat est :", a - b)
elif o == "*":
    print("Le résultat est :", a * b)
elif o == "/":
    if b != 0:
        print("Résultat :", a / b)
    else:
        print("Erreur")
else:
    print("Opérateur invalide.")