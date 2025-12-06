from tkinter import Tk, PhotoImage, Label, Entry, Button
from datetime import datetime 
from PIL import Image, ImageTk

#Función para mostrar fecha y hora actualizada
def fechaHora(event=None):
    hora = datetime.now()
    fecha = hora.strftime("fecha: %Y-%m-%d %H:%M:%S")
    label_fecha.config(text=fecha)
    label_fecha.after(1000,fechaHora)

# Creación de la ventana principal de la aplicación
ventana = Tk()
# Establece el tamaño de la ventana en píxeles (ancho x alto)
ventana.geometry("600x400")
# Define el título que aparecerá en la barra superior de la ventana
ventana.title("Simulación de ataque de fuerza bruta")

# Carga una imagen desde el archivo para usarla como ícono
icon = PhotoImage(file="icon.png")
# Establece el ícono de la ventana (el segundo parámetro True aplica el ícono a todas las ventanas hijas)
ventana.iconphoto(True,icon)

# Función que valida la entrada del usuario en tiempo real
def limitar_caracteres(texto):
    # Permite campo vacío para poder borrar
    if texto == "":
        return True
    # Valida que sean solo dígitos y no supere 4 caracteres
    if texto.isdigit() and len(texto) <= 4:
        return True
    return False

def verificar_entry(event=None):
    if len(entry_pass.get()) == 4:
        button_pass.config(state="normal")
    else:
        button_pass.config(state="disabled")

#Desencriptar la contraseña
# def desencriptar():
#     for i in range(5):
#         label_decripted.config(text=f"{i:04d}")
#         label_decripted.update()
#         label_decripted.after(250)

#Desencriptar la contraseña
def desencriptar():
    tiempo_inicio = datetime.now()
    contador = 0

    def actualizar():
        nonlocal contador
        
        if contador != int(entry_pass.get())+1:
            label_decripted.config(text=f"{contador:04d}")
            contador += 1
            label_decripted.after(15, actualizar)
    
    actualizar()


#Contenido de la ventana
# Crea una etiqueta para el título principal con fuente personalizada
label_title = Label(ventana,text="Simulación de ataque de fuerza bruta",font=("Helvetica",24))
# Empaqueta la etiqueta en el centro de la ventana sin espacio adicional
label_title.pack(anchor="center",pady=0)

# Crea una etiqueta descriptiva para el campo de contraseña
label_pass = Label(ventana,text="Escriba su contraseña:",font=("Helvetica",12))
# Posiciona la etiqueta en coordenadas específicas (x=0, y=85)
label_pass.place(x=0,y=85)

# Registra la función de validación para que tkinter pueda usarla
# '%P' representa el valor propuesto del texto después de cada cambio
validate_caracteres = (ventana.register(limitar_caracteres), '%P')

# Crea un campo de entrada con caracteres ocultos y validación en cada tecla presionada
entry_pass = Entry(show="●",validate="key",validatecommand=validate_caracteres)
# Posiciona el campo de entrada junto a su etiqueta
entry_pass.place(x=170,y=85)
entry_pass.bind("<KeyRelease>",verificar_entry)

button_pass = Button(ventana,text="Desencriptar",font=("Helvetica",12,"bold"), command=desencriptar,state="disabled")
button_pass.place(x=310, y=80)

label_decript = Label(ventana, text="Contraseña desencriptada: ", font=("Helvetica",20))
label_decript.place(x=0,y=130)

label_decripted = Label(ventana,text="0000",font=("Helvetica",20))
label_decripted.place(x=330,y=130)

label_fecha = Label(ventana,text="Fecha:",font=("Helvetica",12))
label_fecha.place(x=0,y=350)

label_autor = Label(ventana,text="Desarrollado por Jesús Adriana", font=("Helvetica",12))
label_autor.place(x=0,y=380)


try:
    uth = Image.open("logoUTH.png").resize((78,50))
    uthImagen = ImageTk.PhotoImage(uth)
    label_logo = Label(ventana,image=uthImagen)
    label_logo.place(x=480,y=320)
    
except Exception as e:
    print(f"Error al cargar la imagen{ e }")


fechaHora()

#Esta linea siempre va al final.
# Inicia el bucle principal de eventos que mantiene la ventana abierta y responde a interacciones
ventana.mainloop()