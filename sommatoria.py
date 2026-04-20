# somma dei primi n numeri interi da eseguire in due modi (parallelo):
# -> iterazione: ciclo for
# -> ricorsione (la funzione richiama se stessa)

# ITERAZIONE
# accumulare una variabile?

# RICORSIONE
# come si può esprimere somma(n) usando somma(n-1)?

# ENTRY POINT
# esegui() che prende input intero, gestite co un valueError
# inserire un paio di stampate, a fondo codice, usate __name__ == "__main__": esegui()


# ITERAZIONE
def somma_iterativa(n):
    #inizializziamo totale assegnandogli come valore 0 
    totale = 0; 
    # ciclo for usiamo con range che andrà da 1 al valore di n
    for i in range(1, n + 1):
        totale += i
        print(f"a questo giro i vale {i}")

    return totale


# RICORSIONE
def somma_ricorsiva(n):
    # iniziamo definendo un caso base: se n è 0 o meno, la somma è 0
    if n <= 0:
        print(f"n vale 0 o meno {n}")

        return 0
    # dopo la verifica rendiamo la funzione ricorsiva
    else:

        return n + somma_ricorsiva(n - 1)

# ENTRY POINT
def esegui():
    print("\n" + "siamo pronti per iniziare! calcoliamo la SOMMATORIA!")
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
    print("\n" + f"ecco il risultato iterativo {somma_iterativa(n)}")
    print(f"ecco il risultato ricorsivo {somma_ricorsiva(n)}")

if __name__ == "__main__":
    esegui()