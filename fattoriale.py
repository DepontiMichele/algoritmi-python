'''Fattoriale'''
# ITERAZIONE
def fattoriale_iterativo(n):
    #inizializziamo risultato assegnandogli come valore 1
    risultato = 1; 
    # ciclo for usiamo con range che andrà da 1 al valore di n
    for i in range(1, n + 1):
        risultato *= i
        print(f"a questo giro i vale {i}")

    return risultato


# RICORSIONE
def fattoriale_ricorsivo(n):
    # iniziamo definendo un caso base: se n è 1 o 0, il fattoriale sarà 1 
    if n <= 1 :
        print(f"n vale 0 o 1 = {n}")

        return 1

    # dopo la verifica rendiamo la funzione ricorsiva
    return n * fattoriale_ricorsivo(n - 1)

# ENTRY POINT
def esegui():
    print("\n" + "siamo pronti per iniziare! calcoliamo il FATTORIALE!")
    while True:
        try:
            n = int (input("inserisci il tuo numero intero: "))
            if n < 0:
                print("il numero deve essere positivo!")
                continue
            if n > 24:
                print("abbi pietà... non mi far stancare il valore deve essere minore di 24")
                continue
            # usciamo dal ciclo se il valore è corretto
            break
        except ValueError:
            print("USA LA TESTA! Inserisci un numero intero.")

    #calcoliamo e stampiamo
    print("\n" + f"ecco il risultato iterativo {fattoriale_iterativo(n)}")
    print(f"ecco il risultato ricorsivo {fattoriale_ricorsivo(n)}")

if __name__ == "__main__":
    esegui()