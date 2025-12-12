import string 
import secrets 
import tkinter as tk 
from tkinter import messagebox 
def generar_contrasena():
    try:
        longitud = int(entry_longitud.get())
        cantidad = int(entry_cantidad.get())
    except ValueError:
        messagebox.showerror("Error","la longitud y la cantidad deben ser numeros.")
        return
    if longitud <= 0 or cantidad <=0:
        messagebox.showerror("Error","La longitud y la cantidad deben ser mayores que 0")
        return
    caracteres = ""
    if var_minus.get():
        caracteres += string.ascii_lowercase
    if var_mayus.get():
        caracteres += string.ascii_uppercase
    if var_nums.get():
        caracteres += string.digits
    if var_simbolos.get():
        caracteres += "!@#$%^&*()-_=+[]{};:,.?/"
        if not caracteres: messagebox.showerror("Error", "Selecciona al menos un tipo de carácter.")
        return
    app_name = entry_app.get().strip()
    text_resultado.delete("1.0", tk.END)
    for i in range(cantidad):
        pwd = "".join(secrets.choice(caracteres) for _ in range(longitud))
        if app_name:
            linea = f"{app_name} #{i+1}: {pwd}\n"
        else:
            linea = f"Contraseña #{i+1}: {pwd}\n"
        text_resultado.insert(tk.END, linea)
        messagebox.showinfo("Listo", "Contraseñas generadas.")
root = tk.Tk()
root.title("Generador de contraseñas")
label_app = tk.Label(root, text="¿Para qué app es la contraseña?")
label_app.grid(row=0, column=0, sticky="w", padx=5, pady=5)
entry_app = tk.Entry(root, width=30)
entry_app.grid(row=0, column=1, padx=5, pady=5)

label_longitud = tk.Label(root, text="Longitud de la contraseña:")
label_longitud.grid(row=1, column=0, sticky="w", padx=5, pady=5)
entry_longitud = tk.Entry(root, width=10)
entry_longitud.insert(0, "12")  # valor por defecto
entry_longitud.grid(row=1, column=1, sticky="w", padx=5, pady=5)

label_cantidad = tk.Label(root, text="¿Cuántas contraseñas?")
label_cantidad.grid(row=2, column=0, sticky="w", padx=5, pady=5)
entry_cantidad = tk.Entry(root, width=10)
entry_cantidad.insert(0, "5")
entry_cantidad.grid(row=2, column=1, sticky="w", padx=5, pady=5)

var_minus = tk.BooleanVar(value=True)
var_mayus = tk.BooleanVar(value=True)
var_nums = tk.BooleanVar(value=True)
var_simbolos = tk.BooleanVar(value=False)

chk_minus = tk.Checkbutton(root, text="Minúsculas", variable=var_minus)
chk_mayus = tk.Checkbutton(root, text="Mayúsculas", variable=var_mayus)
chk_nums = tk.Checkbutton(root, text="Números", variable=var_nums)
chk_simbolos = tk.Checkbutton(root, text="Símbolos", variable=var_simbolos)

chk_minus.grid(row=3, column=0, sticky="w", padx=5)
chk_mayus.grid(row=3, column=1, sticky="w", padx=5)
chk_nums.grid(row=4, column=0, sticky="w", padx=5)
chk_simbolos.grid(row=4, column=1, sticky="w", padx=5)

# Botón generar
btn_generar = tk.Button(root, text="Generar contraseñas", command=generar_contrasena)
btn_generar.grid(row=5, column=0, columnspan=2, pady=10)

# Cuadro de texto para resultados
text_resultado = tk.Text(root, width=50, height=10)
text_resultado.grid(row=6, column=0, columnspan=2, padx=5, pady=5)

root.mainloop()  