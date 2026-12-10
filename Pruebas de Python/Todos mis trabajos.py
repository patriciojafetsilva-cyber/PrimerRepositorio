#BANCO CON INICIO DE SESION 10/12/26

usuario_correcto = "admin"
contrasena_correcta = "1234"
saldo = 999

print("Bienvenido al banco")

while True:
        usuario = input("Ingrese su usario: ").lower()
        clave = input("Ingresa tu clave: ")

        if usuario == usuario_correcto and clave == contrasena_correcta:
            print("Exito")
            break    
        else:
              print("Intenta de nuevo!")
    
print("Que desea hacer en el banco")
print("1 ver saldo")
print("2 retirar")
print("3 agregar dinero")
print("4 salir")
print("")

def saldo_a_ver():
      print(f"{saldo} es tu dinero")

def retirar(saldo):
      try:
            cantidad = float(input("Cuanto desea retirar: "))
      except ValueError:
            print("Eso no es un numero!")
            return saldo

      if saldo >= cantidad:
            saldo -= cantidad
            print(f"{cantidad} retirados con exito!")
            return saldo

      elif saldo < cantidad:
            print(f"Fondos insuficientes tienes {saldo}")
            return saldo
      else:
            print("No valido")

def agregar(saldo):
      try:
            cantidad = float(input("Cuanto desea agregar: "))
      except ValueError:
            print("Eso no es un numero!")
            return saldo

      if cantidad > 0:
            saldo += cantidad
            print(f"{cantidad} agregados con exito!")
            return saldo
      elif cantidad <= 0:
            print("No puedes agregar 0 o negativos!")
            return saldo
      else:
            print("No valido!")

while True:
      
      opcion = input("Selecciona una opcion por su numero: ")

      if opcion == "1":
            print(f"Su saldo es de {saldo}")

      elif opcion == "2":
            saldo = retirar(saldo)

      elif opcion == "3":
            saldo = agregar(saldo)

      elif opcion == "4":
            print("Haz salido con exito!")
            break
      else:
            print("Opcion no valida!")