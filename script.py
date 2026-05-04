import random

# Lista  de artS
e ASCII simple para el saludo
artes = [
    """
    ╭───────────────────────────╮
    │  ¡Hola, viajero estelar! │
    ╰───────────────────────────╯
        \  ^__^
         \ (oo)\_______
           (__)\       )\/\
               ||----w |
               ||     ||
    """,
    """
    ★═════════════════════════★
    ★   ¡Saludos cordiales!   ★
    ★═════════════════════════★
         /\\_/\\  
        ( o.o ) 
         > ^ <  
    """
]

def saludar():
    nombre = input("¿Cómo te llamas? ")
    print(f"\n¡Hola, {nombre}! Qué gusto saludarte.")
    print(random.choice(artes))

if __name__ == "__main__":
    saludar()