# FASE 1: IMPORTACIÓN DE BIBLIOTECAS

# Este módulo carga el modelo entrenado, prepara una imagen
# y obtiene la categoría de equipo médico con mayor probabilidad.

import json

from pathlib import Path

import numpy as np
import tensorflow as tf


# FASE 2: CONFIGURACIÓN DE RUTAS

# Las rutas se calculan desde la ubicación del archivo para que
# funcionen sin escribir una dirección fija de la computadora.

CARPETA_PROYECTO = Path(__file__).resolve().parent.parent

RUTA_MODELO = (
    CARPETA_PROYECTO
    / "modelos"
    / "clasificador_equipos.keras"
)

RUTA_CLASES = (
    CARPETA_PROYECTO
    / "modelos"
    / "nombres_clases.json"
)

UMBRAL_CONFIANZA = 0.70


# FASE 3: INFORMACIÓN DE LOS EQUIPOS

# Cada clase visual se relaciona con su nombre, descripción
# y categoría comercial.

INFORMACION_EQUIPOS = {
    "sistema_ortopedico": {
        "nombre": "Sistema quirúrgico ortopédico",
        "descripcion": (
            "Equipo utilizado como apoyo en procedimientos "
            "relacionados con la especialidad de ortopedia."
        ),
        "categoria": "ortopedia"
    },

    "torre_endoscopia": {
        "nombre": "Torre de endoscopia",
        "descripcion": (
            "Sistema que integra equipos de visualización, "
            "procesamiento de imagen e iluminación para "
            "procedimientos endoscópicos."
        ),
        "categoria": "endoscopia"
    },

    "microscopio_neurocirugia": {
        "nombre": "Microscopio quirúrgico de neurocirugía",
        "descripcion": (
            "Equipo de ampliación y visualización utilizado "
            "como apoyo durante procedimientos de neurocirugía."
        ),
        "categoria": "neurocirugia"
    }
}


# FASE 4: CARGA DEL MODELO Y LAS CLASES

# Se verifica que los archivos descargados de Google Colab existan
# antes de intentar abrirlos.

def cargar_recursos():
    if not RUTA_MODELO.exists():
        raise FileNotFoundError(
            f"No se encontró el modelo en:\n{RUTA_MODELO}"
        )

    if not RUTA_CLASES.exists():
        raise FileNotFoundError(
            f"No se encontró el archivo de clases en:\n{RUTA_CLASES}"
        )

    modelo = tf.keras.models.load_model(
        RUTA_MODELO
    )

    with open(
        RUTA_CLASES,
        "r",
        encoding="utf-8"
    ) as archivo:
        clases = json.load(archivo)

    return modelo, clases


# FASE 5: PREPARACIÓN DE LA IMAGEN

# La imagen se convierte a RGB y se redimensiona a 224 por 224,
# que es el tamaño utilizado durante el entrenamiento.

def preparar_imagen(ruta_imagen):
    ruta_imagen = Path(ruta_imagen)

    if not ruta_imagen.exists():
        raise FileNotFoundError(
            f"No se encontró la imagen:\n{ruta_imagen}"
        )

    imagen = tf.keras.utils.load_img(
        ruta_imagen,
        color_mode="rgb",
        target_size=(224, 224)
    )

    arreglo = tf.keras.utils.img_to_array(
        imagen
    )

    arreglo = np.expand_dims(
        arreglo,
        axis=0
    )

    return arreglo


# FASE 6: CLASIFICACIÓN DEL EQUIPO

# El modelo genera una probabilidad para cada una de las tres clases.
# Se selecciona la clase con la probabilidad más alta.

def clasificar_equipo(ruta_imagen):
    modelo, clases = cargar_recursos()

    imagen = preparar_imagen(
        ruta_imagen
    )

    probabilidades = modelo.predict(
        imagen,
        verbose=0
    )[0]

    indice = int(
        np.argmax(probabilidades)
    )

    confianza = float(
        probabilidades[indice]
    )

    clase = clases[str(indice)]

    informacion = INFORMACION_EQUIPOS.get(
        clase
    )

    if informacion is None:
        raise ValueError(
            f"No existe información para la clase: {clase}"
        )

    probabilidades_por_clase = {
        clases[str(posicion)]: float(probabilidad)
        for posicion, probabilidad in enumerate(
            probabilidades
        )
    }

    return {
        "clase": clase,
        "nombre": informacion["nombre"],
        "descripcion": informacion["descripcion"],
        "categoria": informacion["categoria"],
        "confianza": confianza,
        "resultado_aceptado": (
            confianza >= UMBRAL_CONFIANZA
        ),
        "probabilidades": probabilidades_por_clase
    }


# FASE 7: PRESENTACIÓN DEL RESULTADO

# Si la confianza no alcanza el 70 %, el programa informa que
# la identificación no es suficientemente confiable.

def mostrar_resultado(resultado):
    print("\nRESULTADO DE LA CLASIFICACIÓN")

    if not resultado["resultado_aceptado"]:
        print(
            "No fue posible identificar el equipo "
            "con suficiente confianza."
        )

        print(
            f"Clase con mayor probabilidad: "
            f"{resultado['nombre']}."
        )

        print(
            f"Confianza obtenida: "
            f"{resultado['confianza']:.2%}."
        )

        print(
            "Utiliza una fotografía más clara, completa "
            "y bien iluminada."
        )

    else:
        print(
            "Equipo identificado:",
            resultado["nombre"]
        )

        print(
            "Categoría comercial:",
            resultado["categoria"].title()
        )

        print(
            "Confianza:",
            f"{resultado['confianza']:.2%}"
        )

        print(
            "Descripción:",
            resultado["descripcion"]
        )

    print("\nProbabilidades por clase:")

    for clase, probabilidad in resultado[
        "probabilidades"
    ].items():
        print(
            f"- {clase}: {probabilidad:.2%}"
        )


# FASE 8: EJECUCIÓN DEL MÓDULO

# Al ejecutar este archivo como módulo, el programa solicita
# la ruta completa de una imagen nueva.

if __name__ == "__main__":
    ruta = input(
        "Escribe la ruta completa de la imagen: "
    ).strip().strip('"')

    try:
        resultado = clasificar_equipo(
            ruta
        )

        mostrar_resultado(
            resultado
        )

    except Exception as error:
        print(
            "\nNo fue posible clasificar la imagen."
        )

        print(
            "Detalle:",
            error
        )