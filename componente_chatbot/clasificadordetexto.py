# FASE 1: IMPORTACIÓN DE BIBLIOTECAS Y MÓDULOS

# Se importan las herramientas necesarias para representar los textos
# con TF-IDF, entrenar el clasificador SVM, evaluar sus resultados,
# generar la matriz de confusión y guardar el modelo entrenado.

import joblib
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.svm import LinearSVC
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report,
    confusion_matrix
)

from .datosdetexto import DATOS_TEXTO
from .preprocesamiento import preprocesar_texto
  

# FASE 2: PREPARACIÓN DE LOS DATOS

# Los mensajes se preprocesan antes del entrenamiento.
# El preprocesamiento incluye normalización, tokenización,
# eliminación de stopwords y stemming.
#
# Las intenciones se utilizan como etiquetas para indicar
# a qué categoría pertenece cada mensaje.

mensajes_originales = [
    mensaje
    for mensaje, intencion in DATOS_TEXTO
]

mensajes_procesados = [
    preprocesar_texto(mensaje)
    for mensaje, intencion in DATOS_TEXTO
]

intenciones = [
    intencion
    for mensaje, intencion in DATOS_TEXTO
]


# FASE 3: DIVISIÓN DE ENTRENAMIENTO Y PRUEBA

# El 80 % de los mensajes se utiliza para entrenar el modelo.
# El 20 % restante se utiliza para evaluar su desempeño.
#
# Los mensajes originales también se dividen para poder mostrar
# las frases completas cuando exista una clasificación incorrecta.

(
    mensajes_entrenamiento,
    mensajes_prueba,
    intenciones_entrenamiento,
    intenciones_prueba,
    originales_entrenamiento,
    originales_prueba
) = train_test_split(
    mensajes_procesados,
    intenciones,
    mensajes_originales,
    test_size=0.20,
    random_state=42,
    stratify=intenciones
)


# FASE 4: REPRESENTACIÓN DEL TEXTO CON TF-IDF

# TF-IDF convierte los mensajes preprocesados en vectores numéricos.
# El clasificador utiliza estos valores para encontrar diferencias
# entre las intenciones.
#
# Se usan unigramas y bigramas:
# - Unigrama: una palabra, por ejemplo "mantenimiento".
# - Bigrama: dos palabras, por ejemplo "servicio postventa".

vectorizador = TfidfVectorizer(
    ngram_range=(1, 2),
    min_df=1
)

X_entrenamiento = vectorizador.fit_transform(
    mensajes_entrenamiento
)

X_prueba = vectorizador.transform(
    mensajes_prueba
)


# FASE 5: ENTRENAMIENTO DEL CLASIFICADOR SVM

# LinearSVC aprende a relacionar los vectores TF-IDF con las intenciones.
# Se emplea una SVM lineal porque funciona bien con textos cortos
# representados mediante una gran cantidad de características.

clasificador = LinearSVC()

clasificador.fit(
    X_entrenamiento,
    intenciones_entrenamiento
)


# FASE 6: PREDICCIONES DEL CONJUNTO DE PRUEBA

# El modelo clasifica los mensajes reservados para la evaluación.
# Estas predicciones se comparan con las intenciones reales.

predicciones = clasificador.predict(X_prueba)


# FASE 7: CÁLCULO DE MÉTRICAS

# Las métricas permiten conocer el desempeño general del modelo.
#
# Accuracy indica el porcentaje total de predicciones correctas.
# Precision indica qué tan confiables son las predicciones.
# Recall indica cuántos mensajes reales de cada intención se encontraron.
# F1-score combina precision y recall en un solo resultado.

accuracy = accuracy_score(
    intenciones_prueba,
    predicciones
)

precision = precision_score(
    intenciones_prueba,
    predicciones,
    average="weighted",
    zero_division=0
)

recall = recall_score(
    intenciones_prueba,
    predicciones,
    average="weighted",
    zero_division=0
)

f1 = f1_score(
    intenciones_prueba,
    predicciones,
    average="weighted",
    zero_division=0
)


# FASE 8: MATRIZ DE CONFUSIÓN VISUAL

# La matriz de confusión permite observar las intenciones clasificadas
# correctamente y aquellas que fueron confundidas por el modelo.
#
# La gráfica se guarda como una imagen PNG para poder incluirla
# como evidencia en el documento del proyecto.

def mostrar_matriz_confusion(matriz, etiquetas):
    plt.figure(figsize=(13, 9))

    sns.heatmap(
        matriz,
        annot=True,
        fmt="d",
        cmap="Blues",
        xticklabels=etiquetas,
        yticklabels=etiquetas
    )

    plt.title(
        "Matriz de confusión del clasificador de intenciones"
    )

    plt.xlabel("Intención predicha")
    plt.ylabel("Intención real")

    plt.xticks(
        rotation=45,
        ha="right"
    )

    plt.yticks(rotation=0)

    plt.tight_layout()

    plt.savefig(
        "matriz_confusion_texto.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.show()


# FASE 9: ANÁLISIS DE ERRORES

# Esta función muestra los mensajes en los que la intención predicha
# fue diferente de la intención real.
#
# El análisis permite identificar qué intenciones se confunden y qué
# ejemplos conviene agregar posteriormente al conjunto de entrenamiento.

def mostrar_errores_clasificacion():
    errores = 0

    print("\nMENSAJES CLASIFICADOS INCORRECTAMENTE")

    for mensaje_original, mensaje_procesado, real, predicha in zip(
        originales_prueba,
        mensajes_prueba,
        intenciones_prueba,
        predicciones
    ):
        if real != predicha:
            errores += 1

            print("\nMensaje original:", mensaje_original)
            print("Mensaje procesado:", mensaje_procesado)
            print("Intención real:", real)
            print("Intención predicha:", predicha)
            print("-" * 50)

    if errores == 0:
        print(
            "\nNo se encontraron errores "
            "en el conjunto de prueba."
        )
    else:
        print(
            f"\nTotal de errores encontrados: {errores}"
        )


# FASE 10: PRESENTACIÓN DE LA EVALUACIÓN

# Esta función presenta las métricas generales, el reporte completo,
# la matriz numérica, la matriz visual y el análisis de errores.

def mostrar_evaluacion():
    print("\nEVALUACIÓN DEL CLASIFICADOR")

    print(f"Accuracy: {accuracy:.2%}")
    print(f"Precision: {precision:.2%}")
    print(f"Recall: {recall:.2%}")
    print(f"F1-score: {f1:.2%}")

    print("\nREPORTE DE CLASIFICACIÓN")

    print(
        classification_report(
            intenciones_prueba,
            predicciones,
            zero_division=0
        )
    )

    etiquetas = sorted(set(intenciones))

    matriz = confusion_matrix(
        intenciones_prueba,
        predicciones,
        labels=etiquetas
    )

    print("ORDEN DE LAS INTENCIONES")

    for posicion, etiqueta in enumerate(
        etiquetas,
        start=1
    ):
        print(f"{posicion}. {etiqueta}")

    print("\nMATRIZ DE CONFUSIÓN")

    print(matriz)

    mostrar_matriz_confusion(
        matriz,
        etiquetas
    )

    mostrar_errores_clasificacion()


# FASE 11: PREDICCIÓN DE NUEVOS MENSAJES

# Esta función recibe un mensaje nuevo y realiza tres acciones:
# 1. Preprocesa el texto.
# 2. Lo transforma mediante el vectorizador TF-IDF.
# 3. Predice la intención utilizando el clasificador SVM.
#
# Esta es la función utilizada por flujo_chatbot.py.

def predecir_intencion(mensaje):
    mensaje_procesado = preprocesar_texto(mensaje)

    mensaje_vectorizado = vectorizador.transform(
        [mensaje_procesado]
    )

    intencion = clasificador.predict(
        mensaje_vectorizado
    )[0]

    return intencion


# FASE 12: GUARDADO DEL MODELO

# El clasificador y el vectorizador se guardan mediante joblib.
# Esto permitirá utilizarlos posteriormente sin volver a entrenarlos.

def guardar_modelo():
    joblib.dump(
        clasificador,
        "clasificador_intenciones.pkl"
    )

    joblib.dump(
        vectorizador,
        "vectorizador_tfidf.pkl"
    )

    print(
        "\nModelo guardado como: "
        "clasificador_intenciones.pkl"
    )

    print(
        "Vectorizador guardado como: "
        "vectorizador_tfidf.pkl"
    )


# FASE 13: PRUEBAS MANUALES

# Estas pruebas utilizan mensajes distintos a los ejemplos directos
# del conjunto de entrenamiento.
#
# Permiten verificar si el modelo reconoce diferentes formas
# de expresar una misma intención.

def realizar_pruebas_manuales():
    mensajes_prueba_manual = [
        "Estoy interesado en adquirir dispositivos para una clínica",
        "Quisiera conocer cuánto vale uno de sus productos",
        "Qué documentación solicitan para comprar",
        "El aparato dejó de trabajar después de la compra",
        "Quiero reclamar porque el producto tiene cobertura",
        "Necesito informar un problema con el equipo",
        "La atención que recibí no fue adecuada",
        "Me gustaría saber qué servicios ofrecen",
        "Muchas gracias por la orientación",
        "Ya terminé mi consulta"
    ]

    print("\nPRUEBAS MANUALES")

    for mensaje in mensajes_prueba_manual:
        intencion = predecir_intencion(mensaje)

        print("\nMensaje:", mensaje)
        print("Intención detectada:", intencion)


# FASE 14: EJECUCIÓN DIRECTA DEL MÓDULO

# Esta sección solamente se ejecuta al abrir directamente
# clasificadordetexto.py.
#
# Si el archivo se importa desde flujo_chatbot.py, las pruebas,
# las gráficas y la evaluación no se ejecutarán automáticamente.

if __name__ == "__main__":
    mostrar_evaluacion()
    realizar_pruebas_manuales()
    guardar_modelo()

    print(
    predecir_intencion(
        "Soy responsable de compras de un hospital y necesito una torre de endoscopia"
    )
)