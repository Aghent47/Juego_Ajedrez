def juego_de_ajedrez():
    print("¡Bienvenido al juego de ajedrez!")
    print("Aquí puedes jugar contra la computadora o contra un amigo.")
    print("Selecciona una opción:")
    print("1. Jugar contra la computadora")
    print("2. Jugar contra un amigo")
    
    opcion = input("Ingresa tu opción (1 o 2): ")
    
    if opcion == "1":
        print("Has elegido jugar contra la computadora. ¡Buena suerte!")
        # Aquí podrías agregar la lógica para jugar contra la computadora
    elif opcion == "2":
        print("Has elegido jugar contra un amigo. ¡Diviértanse!")
        # Aquí podrías agregar la lógica para jugar contra un amigo
    else:
        print("Opción no válida. Por favor, selecciona 1 o 2.")
        
        
if __name__ == "__main__":
    juego_de_ajedrez()
