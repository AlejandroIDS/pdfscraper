import ttkbootstrap as tb
from ttkbootstrap.constants import *
from ttkbootstrap.dialogs import Messagebox
from tkinter import filedialog
from clases.pdfscanner import PDFScanner 

def seleccionar_pdf():
    ruta = filedialog.askopenfilename(
        filetypes=[("Archivos PDF", "*.pdf")],
        title="Selecciona un archivo PDF"
    )
    if ruta:
        entrada_pdf.delete(0, 'end')
        entrada_pdf.insert(0, ruta)

def seleccionar_directorio():
    ruta = filedialog.askdirectory(title="Selecciona carpeta de salida")
    if ruta:
        entrada_directorio.delete(0, 'end')
        entrada_directorio.insert(0, ruta)

def analizar_pdf():
    ruta_pdf = entrada_pdf.get()
    ruta_salida = entrada_directorio.get()

    try:
        inicio = int(pag_inicio.get())
        final = int(pag_final.get())

        escaner = PDFScanner(ruta_pdf, inicio, final, carpeta_salida=ruta_salida)
        ruta_csv = escaner.analizar()

        Messagebox.show_info("Éxito", f"Análisis completado.\nCSV creado en:\n{ruta_csv}")

    except Exception as e:
        Messagebox.show_error(title="Error", message=str(e))

# Crear ventana principal
app = tb.Window(themename="pulse")
app.title("PDF Scraper")
app.geometry("600x350")

# Etiqueta y campo para PDF
marco = tb.Frame(app, padding=10)
marco.pack(fill=X, pady=10)

tb.Label(marco, text="Ruta del archivo PDF:").pack(anchor=W)

fila_pdf = tb.Frame(marco)
fila_pdf.pack(fill=X, pady=5)

entrada_pdf = tb.Entry(fila_pdf, width=50)
entrada_pdf.pack(side=LEFT, fill=X, expand=True, padx=(0, 5))

boton_explorar = tb.Button(fila_pdf, text="Explorar", bootstyle=PRIMARY, command=seleccionar_pdf)
boton_explorar.pack(side=LEFT)

# Campo para directorio de salida
tb.Label(marco, text="Directorio de salida:").pack(anchor=W)

fila_dir = tb.Frame(marco)
fila_dir.pack(fill=X, pady=5)

entrada_directorio = tb.Entry(fila_dir, width=50)
entrada_directorio.pack(side=LEFT, fill=X, expand=True, padx=(0, 5))

boton_dir = tb.Button(fila_dir, text="Seleccionar", bootstyle=SECONDARY, command=seleccionar_directorio)
boton_dir.pack(side=LEFT)

# Campos para rango de páginas
fila_paginas = tb.Frame(marco)
fila_paginas.pack(fill=X, pady=(10, 10))

tb.Label(fila_paginas, text="Iniciar en pag:").pack(side=LEFT, padx=(0, 5))
pag_inicio = tb.Entry(fila_paginas, width=10)
pag_inicio.pack(side=LEFT, padx=(0, 15))

tb.Label(fila_paginas, text="Finalizar en pag:").pack(side=LEFT, padx=(0, 5))
pag_final = tb.Entry(fila_paginas, width=10)
pag_final.pack(side=LEFT, padx=(0, 5))

# Botón para analizar el PDF
boton_analizar = tb.Button(marco, text="Analizar PDF", bootstyle=SUCCESS, command=analizar_pdf)
boton_analizar.pack(fill=X, pady=10)

# Ejecutar la app
app.mainloop()
