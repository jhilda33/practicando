# print('hello word')
# nombre = "alex"
# edad = 34
# altura = 1.80
# print (f'me llamo {nombre} tengo {edad} y mido {altura}')

# #operqadores
# #lista []
# mi_lista = ['python', 2025, True, 3.14]
# print(mi_lista)
# ==============================
# HISTORIA DEL HIJO PRÓDIGO
# ==============================

# VARIABLES
nombre = input("Ingresa tu nombre: ")

dinero = 100
dignidad = 50
hambre = 0

print(f"\nBienvenido {nombre}. Has recibido tu herencia de 100 monedas.")

# ==============================
# CONDICIONALES (MENÚ)
# ==============================

print("\n¿Qué deseas hacer?")
print("1. Gastarlo todo en fiestas")
print("2. Invertir una parte")
print("3. Ahorrar")

opcion = input("Elige una opción (1-3): ")

if opcion == "1":
    dinero = 0
    dignidad -= 20
    hambre += 50
    print("\n¡Gastaste todo en fiestas!")
elif opcion == "2":
    dinero += 20
    print("\nInvertiste y ganaste 20 monedas.")
elif opcion == "3":
    print("\nDecidiste ahorrar sabiamente.")
else:
    print("\nOpción no válida.")

print(f"\nEstado actual: Dinero={dinero}, Dignidad={dignidad}, Hambre={hambre}")

# ==============================
# FUNCIONES
# ==============================

def gastar(dinero, dignidad):
    dinero -= 30
    dignidad -= 10
    print("\nGastaste 30 monedas en lujos.")
    return dinero, dignidad


def trabajar(dinero, hambre):
    dinero += 15
    hambre += 10
    print("\nTrabajaste duro y ganaste 15 monedas.")
    return dinero, hambre


# ==============================
# BUCLE
# ==============================

while dinero > 0:
    print("\nSigues viviendo lejos de casa…")
    dinero -= 10
    
    print(f"Dinero restante: {dinero}")
    
    if dinero <= 0:
        print("\nTe has quedado sin dinero y pasas necesidad...")
        break
