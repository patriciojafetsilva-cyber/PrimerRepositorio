#ES PAR O NO 12/10/26

def si_es_par(numero):
    return numero % 2 == 0

while True:
    numero = int(input("Numero par o no par: "))

    if si_es_par(numero):
        print("Si es par")
        
    else:
        print("No es par")