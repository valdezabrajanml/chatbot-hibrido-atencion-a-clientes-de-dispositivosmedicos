# FASE 1: IMPORTACIÓN DE BIBLIOTECAS

# Se importan las herramientas necesarias para normalizar el texto,
# dividirlo en palabras, eliminar stopwords y aplicar stemming.

import re
import unicodedata
import nltk

from nltk.corpus import stopwords
from nltk.tokenize import RegexpTokenizer
from nltk.stem import SnowballStemmer


# FASE 2: DESCARGA Y CONFIGURACIÓN DE RECURSOS

# Las stopwords son palabras frecuentes, como "el", "la", "de" y "para",
# que normalmente aportan poca información para identificar la intención.

nltk.download("stopwords", quiet=True)

tokenizador = RegexpTokenizer(r"\b[a-zA-ZñÑáéíóúÁÉÍÓÚüÜ]+\b")

stopwords_espanol = set(
    stopwords.words("spanish")
)

PALABRAS_INTERROGATIVAS = {
    "que",
    "como",
    "cual",
    "cuales",
    "donde",
    "cuando",
    "quien",
    "quienes",
    "cuanto",
    "cuantos"
}

stopwords_espanol = (
    stopwords_espanol
    - PALABRAS_INTERROGATIVAS
)

stemmer = SnowballStemmer("spanish")


# FASE 3: CORRECCIONES ORTOGRÁFICAS FRECUENTES

# Este diccionario contiene algunos errores de escritura que podrían
# aparecer durante la conversación. Cada error se reemplaza por
# la palabra correcta antes de clasificar el mensaje.

CORRECCIONES = {
    "comorar": "comprar",
    "compprar": "comprar",
    "conprar": "comprar",
    "comprra": "compra",
    "cotisacion": "cotizacion",
    "cotisacion": "cotizacion",
    "cotizacionn": "cotizacion",
    "mantenimento": "mantenimiento",
    "mantenimieto": "mantenimiento",
    "preventibo": "preventivo",
    "correctibo": "correctivo",
    "garntia": "garantia",
    "garantiaa": "garantia",
    "provedor": "proveedor",
    "proveeedor": "proveedor",
    "ospítal": "hospital",
    "ospital": "hospital",
    "incidensia": "incidencia",
    "informasion": "informacion",
    "servisio": "servicio",
    "tegnico": "tecnico",
    "post venta": "postventa"
}


# FASE 4: NORMALIZACIÓN DEL TEXTO

# La normalización convierte el texto a minúsculas, elimina acentos,
# reduce los espacios repetidos y corrige errores frecuentes.

def normalizar(texto):
    texto = texto.lower().strip()

    texto = unicodedata.normalize(
        "NFD",
        texto
    )

    texto = "".join(
        caracter
        for caracter in texto
        if unicodedata.category(caracter) != "Mn"
    )

    texto = re.sub(
        r"\s+",
        " ",
        texto
    )

    for error, correccion in CORRECCIONES.items():
        texto = re.sub(
            rf"\b{re.escape(error)}\b",
            correccion,
            texto
        )

    return texto


# FASE 5: TOKENIZACIÓN

# La tokenización divide el mensaje normalizado en palabras individuales.

def tokenizar(texto):
    texto_normalizado = normalizar(texto)

    tokens = tokenizador.tokenize(
        texto_normalizado
    )

    return tokens


# FASE 6: ELIMINACIÓN DE STOPWORDS

# Se eliminan palabras frecuentes que normalmente no ayudan
# a distinguir una intención de otra.

def eliminar_stopwords(tokens):
    tokens_limpios = [
        token
        for token in tokens
        if token not in stopwords_espanol
    ]

    return tokens_limpios


# FASE 7: APLICACIÓN DE STEMMING

# El stemming reduce las palabras a una raíz aproximada.
# Por ejemplo, "comprar" y "comprando" pueden reducirse
# a una forma semejante.

def aplicar_stemming(tokens):
    tokens_procesados = [
        stemmer.stem(token)
        for token in tokens
    ]

    return tokens_procesados


# FASE 8: PREPROCESAMIENTO COMPLETO

# Esta es la función que utiliza el clasificador.
# Ejecuta la tokenización, eliminación de stopwords y stemming,
# y devuelve el mensaje preparado para TF-IDF.

def preprocesar_texto(texto):
    tokens = tokenizar(texto)

    tokens_limpios = eliminar_stopwords(
        tokens
    )

    tokens_procesados = aplicar_stemming(
        tokens_limpios
    )

    return " ".join(tokens_procesados)


# FASE 9: PRESENTACIÓN DEL PREPROCESAMIENTO

# Esta función muestra cada etapa por separado.
# Puede utilizarse como evidencia del preprocesamiento realizado.

def mostrar_preprocesamiento(texto):
    texto_normalizado = normalizar(texto)

    tokens = tokenizar(texto)

    tokens_limpios = eliminar_stopwords(
        tokens
    )

    tokens_procesados = aplicar_stemming(
        tokens_limpios
    )

    print("\nPREPROCESAMIENTO DEL TEXTO")

    print("\nTexto original:")
    print(texto)

    print("\nTexto normalizado y corregido:")
    print(texto_normalizado)

    print("\nTokens:")
    print(tokens)

    print("\nTokens sin stopwords:")
    print(tokens_limpios)

    print("\nTokens con stemming:")
    print(tokens_procesados)

    print("\nResultado final:")
    print(" ".join(tokens_procesados))


# FASE 10: PRUEBAS DEL PREPROCESAMIENTO

# Esta sección solamente se ejecuta al abrir directamente
# preprocesamiento.py. No se ejecuta cuando otro archivo lo importa.

if __name__ == "__main__":
    mensajes_prueba = [
        "Quiero comorar un equipo.",
        "Necesito una cotisacion.",
        "Soy un provedor.",
        "Necesito mantenimento preventibo.",
        "Quiero hacer válida la garntia."
    ]

    for mensaje in mensajes_prueba:
        mostrar_preprocesamiento(mensaje)

        print("\n" + "-" * 60)
        