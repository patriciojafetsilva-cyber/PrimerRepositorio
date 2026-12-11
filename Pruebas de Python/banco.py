#BANCO CON INICIO DE SESION 10/12/26

usuario_correcto = "admin"
contrasena_correcta = "1234"
saldo = 999

def retirar(saldo):
      try:
            cantidad = float(input("Cuanto desea retirar: "))
      except ValueError:
            print("Eso no es un numero!")
            return saldo

      if cantidad <= 0:
            print("No puedes retirar 0 o negativos!")
            return saldo

      elif saldo >= cantidad:
            saldo -= cantidad
            print(f"{cantidad:.2f} retirados con exito. Tu nuevo saldo es de {saldo:.2f}")
            return saldo

      else:
            print(f"Fondos insuficientes tienes {saldo:.2f}")
            return saldo

def agregar(saldo):
      try:
            cantidad = float(input("Cuanto desea agregar: "))
      except ValueError:
            print("Eso no es un numero!")
            return saldo

      if cantidad > 0:
            saldo += cantidad
            print(f"{cantidad:.2f} agregados con exito. Tu nuevo saldo es de {saldo:.2f}")
            return saldo
      else:
            print("No puedes agregar 0 o negativos!")
            return saldo

print("Bienvenido al banco")
intentos = 3

while intentos > 0:
        usuario = input("Ingrese su usuario: ").lower()
        clave = input("Ingresa tu clave: ")

        if usuario == usuario_correcto and clave == contrasena_correcta:
            print("Exito")
            break    
        else:
              intentos -= 1
              print(f"Intenta de nuevo!, intentos restantes: {intentos}")

if intentos == 0:
      print("Te has quedado sin intentos!")
      exit()
    
print("Que desea hacer en el banco")
print("1 ver saldo")
print("2 retirar")
print("3 agregar dinero")
print("4 salir")
print("")

while True:
      
      opcion = input("Selecciona una opcion por su numero: ")

      if opcion == "1":
            print(f"Su saldo es de {saldo:.2f}")

      elif opcion == "2":
            saldo = retirar(saldo)

      elif opcion == "3":
            saldo = agregar(saldo)

      elif opcion == "4":
            print("Has salido con exito!")
            break
      else:
            print("Opcion no valida!")
