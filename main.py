"fonction sqrt du module math pour calculer des racines carrées"
from math import sqrt

#### Fonction secondaire
def isprime(p):
    # Vérifie si un entier est un nombre premier ou pas
    "elle prend en argument un nombre entier ``p``  et retourne un booléen"
    # votre code ici
    if p<2:
        return False
    for d in range (2,int(sqrt(p))+1):
        if p%d==0:
            return False
    return True


#### Fonction principale

def main():
    "Fait quelques appels à la fonction secondaire permettant de vérifier son bon fonctionnement"
 # vos appels à la fonction secondaire ici
    for n in range(100):
        if isprime(n):
            print(n, end=", ")
print()


if __name__ == "__main__":
    main()
