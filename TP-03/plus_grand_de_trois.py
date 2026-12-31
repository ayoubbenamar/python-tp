a=int(input("saisir le premier nombre :"))
b=int(input("saisir le deuxième nombre :"))
c=int(input("saisir le troisième nombre :")) 

if a>b and a>c:
    print("Le plus grand nombre est :", a)
elif b>c and b>a:
    print("Le plus grand nombre est :", b)
else :
    print("Le plus grand nombre est :" , c)