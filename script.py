import random

# Lista  de artS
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
    print(f"\n🚀 ¡Hola, {nombre}! Bienvenido al programa.")
    print(random.choice(artes))

if __name__ == "__main__":
    saludar()