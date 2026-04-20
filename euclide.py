'''MCD con Algoritmo di Euclide'''

def mcd_iterativo(a , b):
    
    while b != 0: 
        # Il divisore diventa il nuovo numero 'a' e il resto il nuovo 'b'
        a, b = b, a % b
        
    return a


# Approccio Ricorsivo: riduce il problema finché il resto (b) non è zero
def mcd_ricorsivo(a, b):
    if b == 0:
        return a
    else:
        return mcd_ricorsivo(b, a % b)

# ENTRY POINT
def esegui():
    print("\n" + "siamo pronti per iniziare a calcolare l'MCD!")
    while True:
        try:
            a = int (input("inserisci il dividendo: "))
            b = int (input("inserisci il divisore: "))

            if a <= 0 or b <= 0:
                print("i valori devono essere positivi")
                continue
            
            # usciamo dal ciclo se il valore è corretto
            break
        except ValueError:
            print("USA LA TESTA! Inserisci un numero intero.")

    #calcoliamo e stampiamo
    print("\n" + f"ecco il risultato iterativo {mcd_iterativo(a, b)}")
    print(f"ecco il risultato ricorsivo {mcd_ricorsivo(a, b)}")

if __name__ == "__main__":
    esegui()