# FASE 1: IMPORTACIÓN DE BIBLIOTECAS

# Se utilizan herramientas para trabajar con carpetas, copiar archivos,
# detectar imágenes duplicadas y comprobar que puedan abrirse.

import hashlib
import random
import shutil

from pathlib import Path
from PIL import Image, UnidentifiedImageError


# FASE 2: CONFIGURACIÓN DE RUTAS

# La carpeta principal se calcula tomando como referencia la ubicación
# de este archivo. De esta forma, el programa no depende de una ruta
# específica de la computadora.

CARPETA_PROYECTO = Path(__file__).resolve().parent.parent

CARPETA_ORIGINALES = (
    CARPETA_PROYECTO / "imagenes_originales"
)

CARPETA_DATASET = (
    CARPETA_PROYECTO / "dataset_equipos"
)


# FASE 3: CONFIGURACIÓN DEL CONJUNTO DE DATOS

# Las clases deben tener exactamente los mismos nombres utilizados
# en las carpetas de imágenes y en informacion_equipos.py.

CLASES = [
    "sistema_ortopedico",
    "torre_endoscopia",
    "microscopio_neurocirugia"
]

FORMATOS_PERMITIDOS = {
    ".jpg",
    ".jpeg",
    ".png",
    ".webp"
}

PORCENTAJE_ENTRENAMIENTO = 0.70
PORCENTAJE_VALIDACION = 0.15
PORCENTAJE_PRUEBA = 0.15

SEMILLA_ALEATORIA = 42

MINIMO_IMAGENES_POR_CLASE = 20


# FASE 4: VALIDACIÓN DE UNA IMAGEN

# Esta función intenta abrir la imagen y comprobar su contenido.
# También rechaza imágenes demasiado pequeñas, porque pueden perder
# información importante al redimensionarse durante el entrenamiento.

def imagen_valida(ruta_imagen):
    try:
        with Image.open(ruta_imagen) as imagen:
            imagen.verify()

        with Image.open(ruta_imagen) as imagen:
            ancho, alto = imagen.size

        if ancho < 150 or alto < 150:
            return False, (
                f"Resolución demasiado pequeña: "
                f"{ancho} x {alto} píxeles"
            )

        return True, "Imagen válida"

    except UnidentifiedImageError:
        return False, "El archivo no es una imagen reconocible"

    except OSError:
        return False, "La imagen está dañada o no puede abrirse"


# FASE 5: IDENTIFICACIÓN DE IMÁGENES DUPLICADAS

# Se calcula una huella digital SHA-256 para cada archivo.
# Si dos imágenes tienen la misma huella, son copias exactas
# y solo se conserva una de ellas.

def calcular_hash(ruta_imagen):
    generador_hash = hashlib.sha256()

    with open(ruta_imagen, "rb") as archivo:
        while True:
            bloque = archivo.read(8192)

            if not bloque:
                break

            generador_hash.update(bloque)

    return generador_hash.hexdigest()


# FASE 6: OBTENCIÓN DE IMÁGENES VÁLIDAS

# Esta función revisa todos los archivos de una clase y conserva
# únicamente imágenes con formato permitido, resolución suficiente
# y contenido no duplicado.

def obtener_imagenes_validas(carpeta_clase):
    imagenes_validas = []
    hashes_encontrados = set()

    archivos_rechazados = []
    archivos_duplicados = []

    for ruta_archivo in sorted(carpeta_clase.iterdir()):
        if not ruta_archivo.is_file():
            continue

        if ruta_archivo.suffix.lower() not in FORMATOS_PERMITIDOS:
            archivos_rechazados.append(
                (
                    ruta_archivo.name,
                    "Formato no permitido"
                )
            )
            continue

        es_valida, motivo = imagen_valida(
            ruta_archivo
        )

        if not es_valida:
            archivos_rechazados.append(
                (
                    ruta_archivo.name,
                    motivo
                )
            )
            continue

        hash_imagen = calcular_hash(
            ruta_archivo
        )

        if hash_imagen in hashes_encontrados:
            archivos_duplicados.append(
                ruta_archivo.name
            )
            continue

        hashes_encontrados.add(
            hash_imagen
        )

        imagenes_validas.append(
            ruta_archivo
        )

    return (
        imagenes_validas,
        archivos_rechazados,
        archivos_duplicados
    )


# FASE 7: CREACIÓN DE LAS CARPETAS DEL DATASET

# Antes de crear una nueva distribución, se elimina el contenido
# anterior de dataset_equipos. Las fotografías de imagenes_originales
# no se eliminan ni se modifican.

def preparar_carpetas_destino():
    if CARPETA_DATASET.exists():
        shutil.rmtree(
            CARPETA_DATASET
        )

    conjuntos = [
        "entrenamiento",
        "validacion",
        "prueba"
    ]

    for conjunto in conjuntos:
        for clase in CLASES:
            ruta_destino = (
                CARPETA_DATASET
                / conjunto
                / clase
            )

            ruta_destino.mkdir(
                parents=True,
                exist_ok=True
            )


# FASE 8: DIVISIÓN DE LAS IMÁGENES

# Las imágenes se mezclan mediante una semilla fija para que
# la distribución pueda reproducirse en futuras ejecuciones.

def dividir_imagenes(imagenes):
    imagenes = imagenes.copy()

    random.Random(
        SEMILLA_ALEATORIA
    ).shuffle(imagenes)

    total = len(imagenes)

    cantidad_entrenamiento = int(
        total * PORCENTAJE_ENTRENAMIENTO
    )

    cantidad_validacion = int(
        total * PORCENTAJE_VALIDACION
    )

    entrenamiento = imagenes[
        :cantidad_entrenamiento
    ]

    validacion = imagenes[
        cantidad_entrenamiento:
        cantidad_entrenamiento
        + cantidad_validacion
    ]

    prueba = imagenes[
        cantidad_entrenamiento
        + cantidad_validacion:
    ]

    return (
        entrenamiento,
        validacion,
        prueba
    )


# FASE 9: COPIA DE LAS IMÁGENES

# Las imágenes se copian al conjunto correspondiente.
# Los archivos originales permanecen en imagenes_originales.

def copiar_imagenes(
    imagenes,
    conjunto,
    clase
):
    carpeta_destino = (
        CARPETA_DATASET
        / conjunto
        / clase
    )

    for numero, ruta_origen in enumerate(
        imagenes,
        start=1
    ):
        extension = ruta_origen.suffix.lower()

        nombre_destino = (
            f"{clase}_{numero:04d}{extension}"
        )

        ruta_destino = (
            carpeta_destino
            / nombre_destino
        )

        shutil.copy2(
            ruta_origen,
            ruta_destino
        )


# FASE 10: PREPARACIÓN DEL CONJUNTO DE DATOS

# Esta función ejecuta el proceso completo:
# valida, elimina duplicados, divide y copia las imágenes.

def preparar_dataset():
    print("\nPREPARACIÓN DEL CONJUNTO DE IMÁGENES")

    if not CARPETA_ORIGINALES.exists():
        print(
            "\nNo existe la carpeta imagenes_originales."
        )
        return

    preparar_carpetas_destino()

    resumen = {}

    for clase in CLASES:
        carpeta_clase = (
            CARPETA_ORIGINALES
            / clase
        )

        print(
            f"\nRevisando clase: {clase}"
        )

        if not carpeta_clase.exists():
            print(
                "No se encontró la carpeta de esta clase."
            )
            continue

        (
            imagenes,
            rechazados,
            duplicados
        ) = obtener_imagenes_validas(
            carpeta_clase
        )

        print(
            f"Imágenes válidas: {len(imagenes)}"
        )

        print(
            f"Archivos rechazados: {len(rechazados)}"
        )

        print(
            f"Duplicados exactos: {len(duplicados)}"
        )

        if rechazados:
            print("\nArchivos rechazados:")

            for archivo, motivo in rechazados:
                print(
                    f"- {archivo}: {motivo}"
                )

        if duplicados:
            print("\nArchivos duplicados:")

            for archivo in duplicados:
                print(
                    f"- {archivo}"
                )

        if len(imagenes) < MINIMO_IMAGENES_POR_CLASE:
            print(
                f"\nAdvertencia: la clase contiene menos de "
                f"{MINIMO_IMAGENES_POR_CLASE} imágenes válidas."
            )

        (
            entrenamiento,
            validacion,
            prueba
        ) = dividir_imagenes(
            imagenes
        )

        copiar_imagenes(
            entrenamiento,
            "entrenamiento",
            clase
        )

        copiar_imagenes(
            validacion,
            "validacion",
            clase
        )

        copiar_imagenes(
            prueba,
            "prueba",
            clase
        )

        resumen[clase] = {
            "originales_validas": len(imagenes),
            "entrenamiento": len(entrenamiento),
            "validacion": len(validacion),
            "prueba": len(prueba),
            "rechazadas": len(rechazados),
            "duplicadas": len(duplicados)
        }

    mostrar_resumen(
        resumen
    )


# FASE 11: PRESENTACIÓN DEL RESUMEN

# El resumen permite comprobar cuántas imágenes fueron asignadas
# a cada conjunto antes de iniciar el entrenamiento.

def mostrar_resumen(resumen):
    print("\nRESUMEN DE LA DISTRIBUCIÓN")

    if not resumen:
        print(
            "No se procesaron imágenes."
        )
        return

    for clase, cantidades in resumen.items():
        print(f"\nClase: {clase}")

        print(
            "Imágenes originales válidas:",
            cantidades["originales_validas"]
        )

        print(
            "Entrenamiento:",
            cantidades["entrenamiento"]
        )

        print(
            "Validación:",
            cantidades["validacion"]
        )

        print(
            "Prueba:",
            cantidades["prueba"]
        )

        print(
            "Rechazadas:",
            cantidades["rechazadas"]
        )

        print(
            "Duplicadas:",
            cantidades["duplicadas"]
        )

    print(
        "\nEl conjunto de datos fue preparado correctamente."
    )


# FASE 12: EJECUCIÓN DEL MÓDULO

# Esta sección se ejecuta únicamente cuando el archivo se abre
# directamente como módulo.

if __name__ == "__main__":
    preparar_dataset()
    