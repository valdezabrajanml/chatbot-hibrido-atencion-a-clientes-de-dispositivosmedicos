# FASE 1: RESPUESTAS DEL CHATBOT

# Este diccionario contiene las respuestas que el chatbot proporciona
# después de que el clasificador SVM identifica la intención del usuario.
#
# Las respuestas están separadas de los datos de entrenamiento para
# poder modificarlas sin volver a entrenar el modelo.

RESPUESTAS = {
    "saludo": (
        "¡Hola! Soy el asistente virtual de atención al cliente. "
        "Describe brevemente cómo puedo ayudarte."
    ),
    
    "identificar_equipo": (
        "Puedo analizar una imagen para identificar de manera "
        "preliminar el tipo de equipo médico."
    ),
    "ventas": (
        "Identifiqué una solicitud comercial."
    ),

    "requisitos_compra": (
        "Identifiqué una consulta sobre los requisitos de compra."
    ),

    "servicio_postventa": (
        "Identifiqué una solicitud de servicio postventa."
    ),

    "garantia": (
        "Para iniciar una reclamación de garantía, registra la incidencia "
        "en www.garantiaequipomedico.com."
    ),

    "incidencia": (
        "Para reportar una incidencia, registra el problema "
        "en www.quejas.com."
    ),

    "queja": (
        "Para presentar una queja, registra la situación "
        "en www.quejas.com."
    ),

    "informacion_general": (
        "Puedo orientarte sobre ventas, requisitos de compra, "
        "servicio postventa, garantías, incidencias y quejas."
    ),

    "agradecimiento": (
        "Con gusto. Puedes realizar otra consulta o escribir "
        "'salir' para finalizar la atención."
    ),

    "despedida": (
        "El soporte ha finalizado. Gracias por utilizar "
        "nuestro asistente virtual. ¡Hasta luego!"
    )
}