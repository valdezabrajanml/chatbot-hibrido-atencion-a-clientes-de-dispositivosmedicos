# FASE 1: IMPORTACIÓN DE MÓDULOS

# Se integran el clasificador textual, el clasificador visual,
# las respuestas y los datos comerciales.

import re

from .clasificadordetexto import predecir_intencion
from .preprocesamiento import normalizar
from .respuestas import RESPUESTAS
from .datos_comerciales import (
    CATEGORIAS,
    VENDEDORES,
    CORREO_POSTVENTA,
    CORREO_ALTA_PROVEEDOR
)

from componente_visual.clasificar_imagen import (
    clasificar_equipo
)


# FASE 2: COMANDOS PARA FINALIZAR

COMANDOS_SALIDA = {
    "salir",
    "finalizar",
    "terminar",
    "cerrar",
    "adios",
    "hasta luego",
    "nos vemos",
    "fin"
}


def es_comando_salida(mensaje):
    return normalizar(mensaje) in COMANDOS_SALIDA


# FASE 3: IDENTIFICACIÓN DEL TIPO DE CLIENTE

def identificar_tipo_cliente(mensaje):
    texto = normalizar(mensaje)

    if re.search(
        r"\b(medico|medica|doctor|doctora)\b",
        texto
    ):
        return "medico"

    if re.search(
        r"\b(hospital|clinica)\b",
        texto
    ):
        return "hospital"

    if re.search(
        r"\b(proveedor|provedor)\b",
        texto
    ):
        return "proveedor"

    if re.search(
        r"\b(ninguno|ninguna|particular|no pertenezco)\b",
        texto
    ):
        return "no_elegible"

    return None


# FASE 4: VALIDACIÓN DE PROVEEDORES

def identificar_confirmacion(mensaje):
    texto = normalizar(mensaje)

    respuestas_positivas = {
        "si",
        "soy certificado",
        "estoy certificado",
        "si soy certificado",
        "si estoy certificado",
        "proveedor certificado",
        "correcto",
        "confirmo"
    }

    respuestas_negativas = {
        "no",
        "no soy certificado",
        "no estoy certificado",
        "proveedor no certificado",
        "aun no",
        "todavia no"
    }

    if texto in respuestas_positivas:
        return True

    if texto in respuestas_negativas:
        return False

    return None


# FASE 5: IDENTIFICACIÓN DE LA CATEGORÍA COMERCIAL

def identificar_categoria(mensaje):
    texto = normalizar(mensaje)

    equivalencias = {
        "ortopedia": {
            "ortopedia",
            "ortopedico",
            "ortopedica",
            "orto"
        },

        "endoscopia": {
            "endoscopia",
            "endoscopico",
            "endoscopica",
            "endosco"
        },

        "neurocirugia": {
            "neurocirugia",
            "neuroquirurgico",
            "neuroquirurgica",
            "neuro"
        },

        "equipo_medico": {
            "equipo medico",
            "equipos medicos",
            "equipamiento medico"
        }
    }

    for categoria, expresiones in equivalencias.items():
        for expresion in expresiones:
            if re.search(
                rf"\b{re.escape(expresion)}\b",
                texto
            ):
                return categoria

    return None


# FASE 6: IDENTIFICACIÓN DE LA ZONA

def identificar_zona(mensaje):
    texto = normalizar(mensaje)

    zonas = {
        "norte": {
            "norte",
            "zona norte",
            "region norte"
        },

        "centro": {
            "centro",
            "zona centro",
            "region centro"
        },

        "sur": {
            "sur",
            "zona sur",
            "region sur"
        }
    }

    for zona, expresiones in zonas.items():
        for expresion in expresiones:
            if re.search(
                rf"\b{re.escape(expresion)}\b",
                texto
            ):
                return zona

    return None


# FASE 7: IDENTIFICACIÓN DEL TIPO DE ATENCIÓN

# Después de clasificar la imagen, el usuario puede elegir
# atención comercial o servicio postventa.

def identificar_tipo_atencion(mensaje):
    texto = normalizar(mensaje)

    if re.search(
        r"\b(venta|ventas|comprar|cotizacion|vendedor|comercial)\b",
        texto
    ):
        return "ventas"

    if re.search(
        r"\b(postventa|mantenimiento|reparacion|servicio tecnico|soporte)\b",
        texto
    ):
        return "servicio_postventa"

    return None


# FASE 8: RESPUESTA COMERCIAL

def crear_respuesta_comercial(categoria, zona):
    vendedor = VENDEDORES.get(
        categoria,
        {}
    ).get(zona)

    if vendedor is None:
        return (
            "No se encontró un vendedor para la categoría "
            "y la zona proporcionadas."
        )

    nombre_categoria = CATEGORIAS.get(
        categoria,
        categoria.replace("_", " ").title()
    )

    return (
        f"Tu solicitud corresponde a la categoría "
        f"{nombre_categoria} y a la zona {zona.title()}.\n"
        f"Vendedor asignado: {vendedor['nombre']}.\n"
        f"Correo electrónico: {vendedor['correo']}."
    )


# FASE 9: REINICIO DE DATOS TEMPORALES

def reiniciar_datos():
    return {
        "intencion": None,
        "tipo_cliente": None,
        "categoria": None,
        "zona": None,
        "equipo_detectado": None,
        "confianza_visual": None
    }


# FASE 10: CONTINUACIÓN DE LA SOLICITUD

# Si la categoría ya fue detectada por la imagen, el chatbot
# no vuelve a preguntarla y continúa directamente con la zona.

def continuar_solicitud(datos_solicitud):
    intencion = datos_solicitud["intencion"]

    if intencion in {
        "ventas",
        "requisitos_compra"
    }:
        if datos_solicitud["categoria"] is not None:
            print(
                "Chatbot: La categoría fue identificada "
                "mediante la imagen."
            )

            print(
                "Chatbot: Ahora indica tu zona geográfica: "
                "Norte, Centro o Sur.\n"
            )

            return "esperando_zona"

        print(
            "Chatbot: Indica la categoría de tu interés: "
            "Ortopedia, Endoscopia, Neurocirugía "
            "o Equipo Médico.\n"
        )

        return "esperando_categoria"

    if intencion == "servicio_postventa":
        print(
            "Chatbot: Para solicitar mantenimiento preventivo "
            "o correctivo, comunícate con el área de servicio "
            f"postventa mediante el correo {CORREO_POSTVENTA}.\n"
        )

        return "inicio"

    return "inicio"


# FASE 11: PRESENTACIÓN DEL RESULTADO VISUAL

def mostrar_resultado_visual(resultado):
    print("\nChatbot: Resultado de la clasificación visual:")

    print(
        "Chatbot: Equipo identificado:",
        resultado["nombre"]
    )

    print(
        "Chatbot: Categoría comercial:",
        resultado["categoria"].title()
    )

    print(
        "Chatbot: Confianza:",
        f"{resultado['confianza']:.2%}"
    )

    print(
        "Chatbot: Descripción:",
        resultado["descripcion"]
    )

    print(
        "\nChatbot: Esta clasificación es preliminar "
        "y se basa en la imagen proporcionada."
    )


# FASE 12: MENSAJE DE INICIO

def mostrar_inicio():
    print(
        "\nChatbot: ¡Hola! Soy el asistente virtual "
        "de atención al cliente."
    )

    print(
        "Chatbot: Puedo orientarte sobre ventas, requisitos de compra, "
        "servicio postventa, garantías, incidencias y quejas."
    )

    print(
        "Chatbot: También puedo realizar una identificación "
        "preliminar de equipos médicos mediante una imagen."
    )

    print(
        "Chatbot: Describe brevemente cómo puedo ayudarte."
    )

    print(
        "Chatbot: Puedes escribir 'salir' en cualquier momento "
        "para finalizar la atención.\n"
    )
# FASE: CONTROL DE MENSAJES AMBIGUOS

# Los mensajes demasiado breves no contienen información suficiente
# para que el clasificador determine una intención con seguridad.

def es_mensaje_ambiguo(mensaje):
    texto = normalizar(mensaje)

    expresiones_ambiguas = {
        "como",
        "que",
        "cual",
        "porque",
        "no entiendo",
        "tengo dudas",
        "tengo una duda",
        "duda",
        "ayuda"
    }

    return texto in expresiones_ambiguas

# FASE 13: EJECUCIÓN DEL FLUJO CONVERSACIONAL

def ejecutar_chatbot():
    estado = "inicio"
    datos_solicitud = reiniciar_datos()

    mostrar_inicio()

    while True:
        mensaje = input("Usuario: ")

        if es_comando_salida(mensaje):
            print(
                "\nChatbot: El soporte ha finalizado. "
                "Gracias por utilizar nuestro asistente virtual. "
                "¡Hasta luego!\n"
            )
            break

        if not mensaje.strip():
            print(
                "Chatbot: Por favor, escribe una consulta "
                "para poder ayudarte.\n"
            )
            continue
        if estado == "inicio" and es_mensaje_ambiguo(mensaje):
            print(
                "Chatbot: Con gusto puedo orientarte. "
                "Describe un poco más tu duda."
            )

            print(
                "Chatbot: Puedes consultar sobre ventas, requisitos "
                "de compra, servicio postventa, garantías, "
                "incidencias, quejas o identificación de equipos.\n"
            )
            continue
        # Recepción y clasificación de la imagen

        if estado == "esperando_imagen":
            ruta_imagen = mensaje.strip().strip('"')

            try:
                resultado_visual = clasificar_equipo(
                    ruta_imagen
                )

            except Exception as error:
                print(
                    "Chatbot: No fue posible procesar la imagen."
                )

                print(
                    "Chatbot: Detalle:",
                    error
                )

                print(
                    "Chatbot: Verifica la ruta e intenta nuevamente.\n"
                )
                continue

            if not resultado_visual["resultado_aceptado"]:
                print(
                    "Chatbot: No fue posible identificar el equipo "
                    "con suficiente confianza."
                )

                print(
                    "Chatbot: La mayor probabilidad obtenida fue "
                    f"{resultado_visual['confianza']:.2%}."
                )

                print(
                    "Chatbot: Utiliza una fotografía más clara, "
                    "completa y bien iluminada.\n"
                )
                continue

            datos_solicitud["categoria"] = (
                resultado_visual["categoria"]
            )

            datos_solicitud["equipo_detectado"] = (
                resultado_visual["nombre"]
            )

            datos_solicitud["confianza_visual"] = (
                resultado_visual["confianza"]
            )

            mostrar_resultado_visual(
                resultado_visual
            )

            estado = "esperando_tipo_atencion"

            print(
                "\nChatbot: Indica si necesitas atención "
                "comercial o servicio postventa.\n"
            )
            continue

        # Selección de atención después de clasificar la imagen

        if estado == "esperando_tipo_atencion":
            tipo_atencion = identificar_tipo_atencion(
                mensaje
            )

            if tipo_atencion is None:
                print(
                    "Chatbot: Indica si necesitas ventas "
                    "o servicio postventa.\n"
                )
                continue

            datos_solicitud["intencion"] = tipo_atencion
            estado = "esperando_tipo_cliente"

            print(
                "Chatbot: Para continuar, indica si eres "
                "médico, hospital o proveedor.\n"
            )
            continue

        # Validación del cliente

        if estado == "esperando_tipo_cliente":
            tipo_cliente = identificar_tipo_cliente(
                mensaje
            )

            if tipo_cliente is None:
                print(
                    "Chatbot: No pude identificar el tipo de cliente. "
                    "Indica si eres médico, hospital o proveedor.\n"
                )
                continue

            if tipo_cliente == "no_elegible":
                print(
                    "Chatbot: El servicio se encuentra disponible "
                    "únicamente para médicos, hospitales "
                    "y proveedores certificados.\n"
                )

                estado = "inicio"
                datos_solicitud = reiniciar_datos()
                continue

            datos_solicitud["tipo_cliente"] = tipo_cliente

            if tipo_cliente == "proveedor":
                estado = "esperando_certificacion"

                print(
                    "Chatbot: ¿Eres un proveedor certificado? "
                    "Responde sí o no.\n"
                )
                continue

            estado = continuar_solicitud(
                datos_solicitud
            )

            if estado == "inicio":
                datos_solicitud = reiniciar_datos()

            continue

        # Certificación de proveedor

        if estado == "esperando_certificacion":
            certificado = identificar_confirmacion(
                mensaje
            )

            if certificado is None:
                print(
                    "Chatbot: Responde sí si eres proveedor certificado "
                    "o no si todavía no cuentas con certificación.\n"
                )
                continue

            if certificado is False:
                print(
                    "Chatbot: El servicio solo se encuentra disponible "
                    "para proveedores certificados."
                )

                print(
                    "Chatbot: Para solicitar tu alta como proveedor, "
                    f"comunícate al correo "
                    f"{CORREO_ALTA_PROVEEDOR}.\n"
                )

                estado = "inicio"
                datos_solicitud = reiniciar_datos()
                continue

            estado = continuar_solicitud(
                datos_solicitud
            )

            if estado == "inicio":
                datos_solicitud = reiniciar_datos()

            continue

        # Categoría comercial escrita por el usuario

        if estado == "esperando_categoria":
            categoria = identificar_categoria(
                mensaje
            )

            if categoria is None:
                print(
                    "Chatbot: No pude identificar la categoría. "
                    "Escribe Ortopedia, Endoscopia, Neurocirugía "
                    "o Equipo Médico.\n"
                )
                continue

            datos_solicitud["categoria"] = categoria
            estado = "esperando_zona"

            print(
                "Chatbot: Ahora indica tu zona geográfica: "
                "Norte, Centro o Sur.\n"
            )
            continue

        # Zona geográfica

        if estado == "esperando_zona":
            zona = identificar_zona(
                mensaje
            )

            if zona is None:
                print(
                    "Chatbot: No pude identificar la zona. "
                    "Escribe Norte, Centro o Sur.\n"
                )
                continue

            datos_solicitud["zona"] = zona

            respuesta_comercial = crear_respuesta_comercial(
                datos_solicitud["categoria"],
                datos_solicitud["zona"]
            )

            print(
                "\nChatbot:",
                respuesta_comercial
            )

            print(
                "\nChatbot: Puedes realizar otra consulta "
                "o escribir 'salir' para finalizar.\n"
            )

            estado = "inicio"
            datos_solicitud = reiniciar_datos()
            continue

                # Clasificación de una nueva intención textual

        intencion = predecir_intencion(
            mensaje
        )

        if intencion == "identificar_equipo":
            print(
                "Chatbot:",
                RESPUESTAS[intencion]
            )

            print(
                "Chatbot: Escribe la ruta completa "
                "de la imagen del equipo.\n"
            )

            estado = "esperando_imagen"
            continue

        if intencion in {
            "ventas",
            "requisitos_compra",
            "servicio_postventa"
        }:
            datos_solicitud["intencion"] = intencion
            estado = "esperando_tipo_cliente"

            print(
                "Chatbot:",
                RESPUESTAS[intencion]
            )

            print(
                "Chatbot: Para continuar, indica si eres "
                "médico, hospital o proveedor.\n"
            )

            continue

        if intencion == "despedida":
            print(
                "Chatbot: El soporte ha finalizado. "
                "Gracias por utilizar nuestro asistente virtual. "
                "¡Hasta luego!\n"
            )

            break

        respuesta = RESPUESTAS.get(
            intencion,
            "No pude identificar la respuesta correspondiente."
        )

        print(
            "Chatbot:",
            respuesta
        )

        print()