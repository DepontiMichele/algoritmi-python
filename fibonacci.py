'''Fibonacci'''
# calcolare l'n-esimo termine della successione phi:
# phi si comporta in questo modo: 0, 1, 1, 2, 3, 5, 8, 13, 21, 34, ...

def fibonacci_iterativo(n):
    if n <= 0: return 0
    if n == 1: return 1
    
    a, b = 0, 1  # I primi due numeri della sequenza
    for _ in range(2, n + 1):
        # Sommiamo i due precedenti e scaliamo le posizioni
        temp = a + b
        a = b
        b = temp
    return b


# RICORSIONE
def fibonacci_ricorsivo(n):
    # CASI BASE: Senza questi, la funzione chiamerebbe se stessa all'infinito
    if n == 0:
        return 0
    elif n == 1:
        return 1
    # PASSO RICORSIVO
    else:
        return fibonacci_ricorsivo(n - 1) + fibonacci_ricorsivo(n - 2)

# ENTRY POINT
def esegui():
    print("\n" + "siamo pronti per iniziare con FIBONACCI!")
    while True:
        try:
            n = int (input("Quale posizione della sequenza vuoi conoscere? "))

            if n < 0:
                print("la posizione deve essere positiva")
                continue
            if n > 20:
                print("abbi pietà... non mi far stancare, il valore deve essere minore di 20")
                continue
            # usciamo dal ciclo se il valore è corretto
            break
        except ValueError:
            print("USA LA TESTA! Inserisci un numero intero.")

    #calcoliamo e stampiamo
    print("\n" + f"ecco il risultato iterativo {fibonacci_iterativo(n)}")
    print(f"ecco il risultato ricorsivo {fibonacci_ricorsivo(n)}")

if __name__ == "__main__":
    esegui()