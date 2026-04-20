'''questo sarà il menù centrale, l'interfaccia che gestirà e veicolerà i differenti eseguibili'''
#importiamo tutti i calcolatori e rinominiamo la funzione esegui
from sommatoria import esegui as esegui_sommatoria
from fattoriale import esegui as esegui_fattoriale
from potenza import esegui  as esegui_potenza
from fibonacci import esegui as esegui_fibonacci
from euclide import esegui as esegui_euclide

def menu():
    while True:
        print("\n" + "="*80)
        print("                     HUB DEGLI ALGORITMI - MENU PRINCIPALE")
        print("="*80)
        print("1. Calcola SOMMATORIA")
        print("2. Calcola FATTORIALE")
        print("3. Calcola POTENZA")
        print("4. Calcola FIBONACCI")
        print("5. Calcola l'MCD con Euclide")
        print("0. ESCI")
        print("-" * 80)
        
        scelta = input("Seleziona l'algoritmo da avviare: ")
        #eseguiamo l'algoritmo in base all'input
        if scelta == "1":
            esegui_sommatoria()
        elif scelta == "2":
            esegui_fattoriale()
        elif scelta == "3":
            esegui_potenza()
        elif scelta == "4":
            esegui_fibonacci() 
        elif scelta == "5":
            esegui_euclide()   
        elif scelta == "0":
            print("Spegnimento sistema... Arrivederci!")
            break
        else:
            print("ERRORE: Scelta non valida. Inserisci un numero tra le opzioni date.")
    
# Punto di ingresso del Runner
if __name__ == "__main__":
    menu()