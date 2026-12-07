import json
import random
import urllib.request

# Dirección de la API de platos típicos de Colombia
URL = "https://api-colombia.com/api/v1/TypicalDish"


def pedir_datos(url):
    # Se conecta a la API y convierte la respuesta JSON en datos de Python
    try:
        respuesta = urllib.request.urlopen(url)
        texto = respuesta.read().decode("utf-8")
        return json.loads(texto)
    except Exception as e:
        print(f"Error al pedir datos de {url}: {e}")
        return None


def dish_fetch(num):
    # Recibe un número y devuelve un diccionario con la información de ese plato
    datos = pedir_datos(URL + "/" + str(num))

    if datos is None:
        return None

    plato = {
        "id": datos.get("id", num),
        "name": datos.get("name", ""),
        "description": datos.get("description", ""),
        "ingredients": datos.get("ingredients", "")
    }

    return plato


def mostrar_menu(platos):
    print("\n--- MENÚ DE PLATOS TÍPICOS ---")

    for plato in platos:
        print(str(plato["id"]) + ". " + plato["name"])


def mostrar_plato(plato):
    print("\n🍽️ " + plato["name"])
    print("Descripción: " + plato["description"])
    print("Ingredientes: " + plato["ingredients"])


def main():
    print("¡Bienvenido/a al menú de platos típicos de Colombia! 🇨🇴")

    nombre = input("¿Cómo te llamas? ")
    print("Mucho gusto, " + nombre + ". ¡Vamos a ver qué hay para comer!")

    # Cargamos todos los platos desde la API
    platos = pedir_datos(URL)

    if platos is None:
        print("No pude cargar el menú, pero puedes buscar platos por número.")
        platos = []

    opcion = ""

    while opcion != "4":

        print("\n¿Qué quieres hacer?")
        print("1. Ver el menú")
        print("2. Ver un plato por su número")
        print("3. Plato sorpresa 🎲")
        print("4. Salir")

        opcion = input("Elige una opción: ")

        if opcion == "1":

            if len(platos) == 0:
                print("El menú no está disponible ahora mismo.")
            else:
                mostrar_menu(platos)

        elif opcion == "2":

            numero = input("Escribe el número del plato (1-68): ")

            if numero.isdigit():

                numero = int(numero)

                if 1 <= numero <= 68:

                    plato = dish_fetch(numero)

                    if plato is None:
                        print("No encontré ese plato 😕")
                    else:
                        mostrar_plato(plato)

                else:
                    print("Por favor ingresa un número entre 1 y 68.")

            else:
                print("Por favor escribe un número válido.")

        elif opcion == "3":

            if len(platos) == 0:
                print("No puedo sorprenderte porque el menú no está disponible 😕")

            else:
                # random.choice escoge un plato al azar de la lista
                elegido = random.choice(platos)

                print("\n🎲 ¡Tu plato sorpresa, " + nombre + "!")

                plato = dish_fetch(elegido["id"])

                if plato is None:
                    print("No pude traer ese plato, intenta de nuevo.")
                else:
                    mostrar_plato(plato)

        elif opcion == "4":
            print("¡Gracias por venir, " + nombre + "! Buen provecho 👋")

        else:
            print("Esa opción no existe, elige 1, 2, 3 o 4.")


if __name__ == "__main__":
    main()