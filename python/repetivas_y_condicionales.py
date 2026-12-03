print("================================")
print("BIENVENIDO A LA CALCULADORA 2.0")
print("================================")

while True:
    print("elije una opcion")
    print("")
    print("1. suma")
    print("2. resta")
    print("3. multiplicacion")
    print("4. division")
    print("5. potencia")
    print("6. radicacion")
    print("7. salir")

    opcion = input("opcion: ")

    if opcion == "1":
        num1 = input("ingresa un numero: ")
        num1 = int(num1)
        num2 = input("ingresa el segundo numero: ")
        num2 = int(num2)
        print("el resultado es:", num1 + num2 )

    elif opcion == "2":
        num1 = input("ingrese el primer numero: ")
        num1 = int(num1)
        num2 = input("ingrese el segundo numero: ")
        num2 = int(num2)
        print("el resultado es:", num1 - num2 )

    elif opcion == "3":
        num1 = input("ingrese el primer numero: ")
        num1 = int(num1)
        num2 = input("ingrese el segundo numero: ")
        num2 = int(num2)
        print("el resultado es :", num1 * num2 )

    elif opcion == "4":
        num1 = input("ingrese el primer numero: ")
        num1 = int(num1)
        num2 = input("ingrese el segundo numero: ")
        num2 = int(num2)
        print("el resultado es :", num1 / num2)

    elif opcion == "5":
        num1 = input("ingrese el primer numero : ")
        num1 = int(num1)
        num2 = input("ingrese el segundo numero: ")
        num2 = int(num2)
        print("la respuesta es :", num1 ** num2 )

    elif opcion == "6":
        num1 = input("ingrese el primer numero : ")
        num1 = int(num1)
        num2 = input("ingrese el segundo numero : ")
        num2 = int(num2)
        print("la respuesta es :",num1**(1/num2))

    elif opcion == "7":
        print("grasias por usar") 
        break

    else:
        print("opcion incorrecta ,intente de nuevo:(")

print("===============================")
print("    HASTA PRONTO :)")
print("===============================")

