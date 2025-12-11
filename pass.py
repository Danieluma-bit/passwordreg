import secrets
import string 
def generar_password(longitud=16):
    caracteres = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(secrets.choice(caracteres) for _ in range (longitud ))
    return password
app = input("\npara que aplicacion es la app ?")
longitud = int(input("\nde cuantos caracteres ?"))
cantidad = int(input("\ncuantas contrasenas ?"))
print("\nGenerando Contrasenas para: {app}\n")
with open("passwords.txt", "a", encoding="utf-8") as f:
 for i in range(cantidad):
  pwd = generar_password(longitud)
  linea = f"{i+1}. {pwd}\n"
  print(linea, end="")
  f.write(linea)
  print("\ntambien se guardaron password.txt")