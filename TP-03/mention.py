n=float(input("entrer votre note :"))

if n < 0 or n > 20:
    print("ERROR")
elif n >= 16:
    print("Très bien")
elif n>=14:
    print("Bien")
elif n>=12:
    print("Assez bien")
elif n>=10:
    print("Passaable")
else :
    print("Non admis")   
