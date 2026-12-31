# Demander le nombre de valeurs
N=int(input('N?'))

# Initialiser la somme
S=0

# Lire les N valeurs et calculer la somme
for I in range(1,N+1):
    X=int(input('X?'))
    S=S+X
# Afficher le résultat
print('Somme='+str(S))