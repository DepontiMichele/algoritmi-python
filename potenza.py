'''Potenza'''
# ITERAZIONE
def potenza_iterativa(n,k):
    #inizializziamo risultato assegnandogli come valore 1
    risultato = 1; 
    # ciclo for usiamo con range che andrà da 1 al valore di n
    for _ in range(k):
        risultato *= n

    return risultato


# RICORSIONE
def potenza_ricorsiva(n, k):
    # iniziamo definendo un caso base: se k è 0, la potenza sarà sempre 1 
    if k == 0 :

        return 1

    # dopo la verifica rendiamo la funzione ricorsiva
    return n * potenza_ricorsiva(n, k - 1)

# ENTRY POINT
def esegui():
    print("\n" + "siamo pronti per iniziare! calcoliamo la POTENZA!")
    while True:
        try:
            n = int (input("inserisci il tuo numero intero: "))
            k = int (input("inserisci l'esponente: "))
            if n < 0 or k < 0:
                print("sia il numero che l'esponente devono essere positivi!")
                continue
            if n > 24 or k > 24:
                print("abbi pietà... non mi far stancare, il valore deve essere minore di 24")
                continue
            # usciamo dal ciclo se il valore è corretto
            break
        except ValueError:
            print("USA LA TESTA! Inserisci un numero intero.")

    #calcoliamo e stampiamo
    print("\n" + f"ecco il risultato iterativo {potenza_iterativa(n,k)}")
    print(f"ecco il risultato ricorsivo {potenza_ricorsiva(n,k)}")

if __name__ == "__main__":
    esegui()