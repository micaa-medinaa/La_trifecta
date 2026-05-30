

while True:

    numero = input("Ingrese un numero entero: ")


    if numero.isdigit():  # verifica que sea número entero positivo
        numero = int(numero)
        
        if numero != 0:
            print("Comenzamos")
            palabra = input( "Ahora ingresa una palabra : ")
            print(palabra, "tiene", len(palabra) , "letras")
            factorial = 1
            largo = len(palabra)
            for i in range(1, largo + 1):
                factorial *= i
            print("El factorial es:", factorial)
            if factorial % 2 == 0:
                print("El factorial es par")
            else:
                print("El factorial es impar")
        else:
            print("Finaliza")
    else:
        print("Finaliza")
    
