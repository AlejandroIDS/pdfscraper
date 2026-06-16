import os
import csv
import pdfplumber
from PIL import Image
from collections import defaultdict
import unicodedata

class PDFScanner:
    def __init__(self, ruta_pdf, pagina_inicio, pagina_final, carpeta_salida="resultados"):
        self.ruta_pdf = ruta_pdf
        self.pagina_inicio = pagina_inicio
        self.pagina_final = pagina_final
        self.carpeta_salida = carpeta_salida or "resultados"
        os.makedirs(self.carpeta_salida, exist_ok=True)
        

    def normalizar_texto(self, texto):
        return unicodedata.normalize("NFKC", texto)
                    

    def extraer_titulo_italico(self, caracteres):
        lineas_italicas = defaultdict(str)

        for char in caracteres:
            fuente = char.get("fontname", "").lower()
            if "italic" in fuente or "oblique" in fuente:
                top = round(char["top"], 1)  # Agrupar por altura
                lineas_italicas[top] += char.get("text", "")

        # Ordenar por altura (más arriba en la página)
        for _, linea in sorted(lineas_italicas.items()):
            texto = linea.strip()
            if len(texto) > 5:
                return self.normalizar_texto(texto.replace(" ", "_")[:40])


        return "sin_titulo"

   

    def analizar(self):
        datos_csv = []

        with pdfplumber.open(self.ruta_pdf) as pdf:
            for i in range(self.pagina_inicio - 1, self.pagina_final):
                pagina = pdf.pages[i]
                numero_pagina = i + 1
                caracteres = pagina.chars

                # Extraer título en itálicas
                titulo = self.extraer_titulo_italico(caracteres)

                # Extraer primera imagen
                imagenes = pagina.images
                if imagenes:
                    img_info = imagenes[0]
                    imagen_extraida = pagina.crop((img_info["x0"], img_info["top"], img_info["x1"], img_info["bottom"])).to_image(resolution=300)
                    nombre_img = f"{titulo}.png"
                    ruta_img = os.path.join(self.carpeta_salida, nombre_img)
                    imagen_extraida.save(ruta_img, format="PNG")
                else:
                    nombre_img = "sin_imagen"

                # Extraer texto debajo de la imagen
                texto_bajo = ""
                if imagenes:
                    y_min = imagenes[0]["bottom"]
                    altura_pagina = pagina.height

                    # Definir un área desde justo debajo de la imagen hasta antes del pie de página
                    margen_inferior = 40
                    caja = (0, y_min, pagina.width, altura_pagina - margen_inferior)

                    # Recorta la página y extrae el texto en esa área


                    seccion = pagina.within_bbox(caja)
                    texto_bajo = self.normalizar_texto(seccion.extract_text() or "")


                datos_csv.append({
                    "pagina": numero_pagina,
                    "titulo": titulo.replace("_", " "),
                    "texto": texto_bajo
                })

        # Guardar CSV
        ruta_csv = os.path.join(self.carpeta_salida, "resultados.csv")
        with open(ruta_csv, mode="w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=["pagina", "titulo", "texto"])
            writer.writeheader()
            writer.writerows(datos_csv)

        return ruta_csv


