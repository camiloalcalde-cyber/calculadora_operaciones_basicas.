import tkinter as tk
from tkinter import ttk, messagebox
from math import isfinite


# FUNCIONES

def obtener_numero(campo, nombre):
    """Lee un campo Entry, valida que no esté vacío y lo convierte en número."""
    valor = campo.get().strip().replace(",", ".")

    if valor == "":
        raise ValueError(f"Debes ingresar el {nombre}.")

    try:
        numero = float(valor)
    except ValueError:
        raise ValueError(f"El {nombre} debe ser un número válido.")

    if not isfinite(numero):
        raise ValueError(f"El {nombre} debe ser un número finito.")

    return numero


def calcular():
    """Valida las entradas, realiza la operación y actualiza resultado e historial."""
    try:
        num1 = obtener_numero(entrada1, "primer valor")
        num2 = obtener_numero(entrada2, "segundo valor")
        operacion = combo_operacion.get()

        if operacion == "Suma (+)":
            resultado = num1 + num2
            simbolo = "+"

        elif operacion == "Resta (-)":
            resultado = num1 - num2
            simbolo = "-"

        elif operacion == "Multiplicación (*)":
            resultado = num1 * num2
            simbolo = "*"

        elif operacion == "División (/)":
            if num2 == 0:
                raise ValueError("No se puede dividir entre cero.")

            resultado = num1 / num2
            simbolo = "/"

        elif operacion == "Potencia (**)":
            try:
                resultado = num1 ** num2
            except ZeroDivisionError:
                raise ValueError(
                    "No se puede elevar cero a un exponente negativo."
                )
            except OverflowError:
                raise ValueError("El resultado es demasiado grande.")

            if isinstance(resultado, complex):
                raise ValueError(
                    "Esta calculadora no admite resultados complejos."
                )

            simbolo = "**"

        else:
            raise ValueError("Selecciona una operación.")

        if not isfinite(resultado):
            raise ValueError("El resultado es demasiado grande.")

        resultado_texto = f"{resultado:.10g}"
        etiqueta_resultado.config(text=resultado_texto)

        historial.config(state="normal")
        historial.insert(
            tk.END,
            f"{num1:g} {simbolo} {num2:g} = {resultado_texto}\n"
        )
        historial.see(tk.END)
        historial.config(state="disabled")

    except ValueError as error:
        messagebox.showerror("Error", str(error))


def limpiar():
    """Borra los campos y restablece la calculadora."""
    entrada1.delete(0, tk.END)
    entrada2.delete(0, tk.END)
    combo_operacion.current(0)
    etiqueta_resultado.config(text="0")
    entrada1.focus()


def limpiar_historial():
    """Vacía el historial de operaciones."""
    historial.config(state="normal")
    historial.delete("1.0", tk.END)
    historial.config(state="disabled")


# VENTANA PRINCIPAL

ventana = tk.Tk()
ventana.title("Calculadora de operaciones básicas")
ventana.geometry("480x620")
ventana.minsize(440, 580)
ventana.resizable(True, True)


# ESTILOS

estilo = ttk.Style()
estilo.theme_use("clam")

estilo.configure(
    "Titulo.TLabel",
    font=("Arial", 18, "bold"),
    foreground="#1D3557"
)

estilo.configure(
    "Normal.TLabel",
    font=("Arial", 10)
)

estilo.configure(
    "Resultado.TLabel",
    font=("Arial", 22, "bold"),
    foreground="#16803C"
)

estilo.configure(
    "TButton",
    font=("Arial", 9, "bold"),
    padding=6
)


# ORGANIZACIÓN DE LOS COMPONENTES

marco = ttk.Frame(ventana, padding=16)
marco.pack(fill="both", expand=True)

ttk.Label(
    marco,
    text="CALCULADORA BÁSICA",
    style="Titulo.TLabel"
).pack(pady=(0, 3))

ttk.Label(
    marco,
    text="Realiza operaciones aritméticas sencillas",
    style="Normal.TLabel"
).pack(pady=(0, 12))

ttk.Label(
    marco,
    text="Primer valor:",
    style="Normal.TLabel"
).pack(anchor="w", pady=(3, 2))

entrada1 = ttk.Entry(marco, font=("Arial", 11))
entrada1.pack(fill="x", ipady=4)

ttk.Label(
    marco,
    text="Segundo valor:",
    style="Normal.TLabel"
).pack(anchor="w", pady=(9, 2))

entrada2 = ttk.Entry(marco, font=("Arial", 11))
entrada2.pack(fill="x", ipady=4)

ttk.Label(
    marco,
    text="Selecciona una operación:",
    style="Normal.TLabel"
).pack(anchor="w", pady=(9, 2))

combo_operacion = ttk.Combobox(
    marco,
    values=[
        "Suma (+)",
        "Resta (-)",
        "Multiplicación (*)",
        "División (/)",
        "Potencia (**)"
    ],
    state="readonly",
    font=("Arial", 10)
)

combo_operacion.current(0)
combo_operacion.pack(fill="x", ipady=3)

marco_botones = ttk.Frame(marco)
marco_botones.pack(fill="x", pady=12)

boton_calcular = ttk.Button(
    marco_botones,
    text="CALCULAR",
    command=calcular
)

boton_calcular.pack(
    side="left",
    fill="x",
    expand=True,
    padx=(0, 5)
)

boton_limpiar = ttk.Button(
    marco_botones,
    text="LIMPIAR CAMPOS",
    command=limpiar
)

boton_limpiar.pack(
    side="left",
    fill="x",
    expand=True,
    padx=(5, 0)
)

ttk.Label(
    marco,
    text="RESULTADO:",
    style="Normal.TLabel"
).pack(pady=(2, 0))

etiqueta_resultado = ttk.Label(
    marco,
    text="0",
    style="Resultado.TLabel"
)

etiqueta_resultado.pack(pady=(0, 8))

ttk.Label(
    marco,
    text="Historial de operaciones:",
    style="Normal.TLabel"
).pack(anchor="w", pady=(5, 3))

marco_historial = ttk.Frame(marco)
marco_historial.pack(fill="both", expand=True)

historial = tk.Text(
    marco_historial,
    height=4,
    font=("Arial", 10),
    state="disabled",
    wrap="word"
)

historial.pack(side="left", fill="both", expand=True)

barra = ttk.Scrollbar(
    marco_historial,
    orient="vertical",
    command=historial.yview
)

barra.pack(side="right", fill="y")
historial.config(yscrollcommand=barra.set)

ttk.Button(
    marco,
    text="BORRAR HISTORIAL",
    command=limpiar_historial
).pack(fill="x", pady=(8, 0))


# TECLADO Y EJECUCIÓN

ventana.bind("<Return>", lambda evento: calcular())
entrada1.focus()
ventana.mainloop()
