from agente.reglas_decision import ACCIONES


class AgenteHibrido:

    def __init__(self):

        self.contexto = {

            "intencion": None,

            "cliente": None,
            "categoria": None,
            "zona": None,

            "institucion": None,
            "contacto": None,
            "correo": None,
            "telefono": None,

            "equipo": None,
            "modelo": None,
            "serie": None,

            "descripcion": None
        }
        
    def detectar_respuesta_contextual(
        self,
        mensaje
    ):

        if self.contexto["institucion"] is None:

            self.contexto["institucion"] = mensaje
            return True

        if self.contexto["contacto"] is None:

            self.contexto["contacto"] = mensaje
            return True

        if self.contexto["correo"] is None:

            self.contexto["correo"] = mensaje
            return True

        if self.contexto["telefono"] is None:

            self.contexto["telefono"] = mensaje
            return True

        return False
    
    def extraer_cliente(self, texto):

        texto = texto.lower()

        if "hospital" in texto:
            return "hospital"

        if "medico" in texto or "médico" in texto:
            return "medico"

        if "proveedor" in texto:
            return "proveedor"

        return None
    
    def siguiente_pregunta(self):

        faltantes = self.obtener_datos_faltantes()

        if not faltantes:
            return None

        preguntas = {

            "institucion":
                "¿Cuál es el nombre de la institución?",

            "contacto":
                "¿Cuál es el nombre de la persona de contacto?",

            "correo":
                "¿Cuál es el correo electrónico de contacto?",

            "telefono":
                "¿Cuál es el teléfono de contacto?"
        }

        return preguntas[faltantes[0]]

    def extraer_categoria(self, texto):

        texto = texto.lower()

        if (
            "endoscopia" in texto
            or "torre" in texto
            or "laparoscopia" in texto
        ):
            return "endoscopia"

        if (
            "neurocirugia" in texto
            or "neurocirugía" in texto
            or "microscopio" in texto
        ):
            return "neurocirugia"

        if (
            "ortopedia" in texto
            or "traumatologia" in texto
            or "traumatología" in texto
        ):
            return "ortopedia"

        return None


    def extraer_zona(self, texto):

        texto = texto.lower()

        if "norte" in texto:
            return "norte"

        if "centro" in texto:
            return "centro"

        if "sur" in texto:
            return "sur"

        return None

    def obtener_datos_faltantes(self):

        requeridos = [
            "institucion",
            "contacto",
            "correo",
            "telefono"
        ]

        faltantes = []

        for campo in requeridos:

            if not self.contexto[campo]:
                faltantes.append(campo)

        return faltantes



    def actualizar_contexto(
        self,
        campo,
        valor
    ):

        if (
            campo in self.contexto
            and valor is not None
        ):
            self.contexto[campo] = valor

    def decidir(
        self,
        intencion,
        mensaje=None,
        cliente=None,
        categoria=None,
        zona=None,
        certificado=None
    ):

        if mensaje:
  
            texto = mensaje.lower()

            if (
                "torre" in texto
                or "endoscopia" in texto
                or "microscopio" in texto
                or "neurocirugia" in texto
                or "neurocirugía" in texto
                or "ortopedia" in texto
                or "traumatologia" in texto
                or "traumatología" in texto
            ):

                if intencion == "requisitos_compra":
                    intencion = "ventas"

            cliente_detectado = (
                self.extraer_cliente(mensaje)
            )

            categoria_detectada = (
                self.extraer_categoria(mensaje)
            )

            zona_detectada = (
                self.extraer_zona(mensaje)
            )

            if cliente is None:
                cliente = cliente_detectado

            if categoria is None:
                categoria = categoria_detectada

            if zona is None:
                zona = zona_detectada
                
            self.actualizar_contexto(
                    "cliente",
                    cliente
                )

            self.actualizar_contexto(
                    "categoria",
                    categoria
                )

            self.actualizar_contexto(
                    "zona",
                    zona
                )

            self.actualizar_contexto(
                    "intencion",
                    intencion
                )


            if cliente:
                self.contexto["cliente"] = cliente

            if categoria:
                self.contexto["categoria"] = categoria

            if zona:
                self.contexto["zona"] = zona

            if intencion:
                self.contexto["intencion"] = intencion           
        
        print("CONTEXTO")
        print(self.contexto)
        print("----------------")

        # SALUDO

        if intencion == "saludo":

            return {
                "accion": "saludar",
                "mensaje": (
                    "👋 Hola. ¿En qué puedo ayudarte?"
                )
            }

        # -------------------------
        # AGRADECIMIENTO
        # -------------------------

        if intencion == "agradecimiento":

            return {
                "accion": "responder_agradecimiento",
                "mensaje": (
                    "✅ Fue un placer ayudarte."
                )
            }

        # -------------------------
        # DESPEDIDA
        # -------------------------

        if intencion == "despedida":

            return {
                "accion": "finalizar",
                "mensaje": (
                    "👋 Gracias por utilizar el sistema."
                )
            }

        # -------------------------
        # IDENTIFICACIÓN
        # -------------------------

        if intencion == "identificar_equipo":

            return {
                "accion": "solicitar_imagen",
                "mensaje": (
                    "🖼️ Por favor cargue una imagen "
                    "en la pestaña 'Clasificar Equipo'."
                )
            }

        # -------------------------
        # INFORMACIÓN GENERAL
        # -------------------------

        if intencion == "informacion_general":

            return {
                "accion": "mostrar_catalogo",
                "mensaje": (
                    "📋 Puedo ayudarte con:\n\n"
                    "✅ Ventas\n"
                    "✅ Identificación de equipos\n"
                    "✅ Servicio postventa\n"
                    "✅ Garantías\n"
                    "✅ Incidencias técnicas\n"
                    "✅ Quejas y reclamaciones\n\n"
                    "¿Cómo puedo ayudarte?"
                )
            }

      # REQUISITOS DE COMPRA

        if intencion == "requisitos_compra":

            return {
                "accion": "informar_requisitos_compra",
                "mensaje": (
                    "Para realizar una compra normalmente se requiere:\n\n"
                    "• Nombre de la institución\n"
                    "• Nombre del contacto\n"
                    "• Correo electrónico\n"
                    "• Teléfono\n"
                    "• Equipo de interés\n\n"
                    "¿Desea iniciar una solicitud comercial?"
                )
            }

        # -------------------------
        # VENTAS
        # -------------------------

        if intencion == "ventas":

            print("CLIENTE:", cliente)
            print("CATEGORIA:", categoria)
            print("ZONA:", zona)

            if cliente is None:

                return {
                    "accion": "solicitar_cliente",
                    "mensaje": (
                        "¿Es usted hospital, médico o proveedor?"
                    )
                }

            if cliente == "proveedor":

                if certificado is None:

                    return {
                        "accion": "validar_certificacion",
                        "mensaje": (
                            "¿Cuenta con certificación vigente?"
                        )
                    }

                if certificado is False:

                    return {
                        "accion": "alta_proveedor",
                        "mensaje": (
                            "Será necesario iniciar "
                            "el proceso de alta como proveedor."
                        )
                    }

            if categoria is None:

                return {
                    "accion": "solicitar_categoria",
                    "mensaje": (
                        "¿Qué categoría le interesa?\n\n"
                        "- ortopedia\n"
                        "- endoscopia\n"
                        "- neurocirugia"
                    )
                }

            if zona is None:

                return {
                    "accion": "solicitar_zona",
                    "mensaje": (
                        "¿En qué zona se encuentra?\n\n"
                        "- norte\n"
                        "- centro\n"
                        "- sur"
                    )
                }

            return {
                "accion": "asignar_vendedor",
                "mensaje": (
                    f"✅ Su solicitud será canalizada "
                    f"al área comercial de {categoria} "
                    f"para la zona {zona}."
                ),
                "categoria": categoria,
                "zona": zona
            }
      
        # -------------------------
        # POSTVENTA
        # -------------------------

        if intencion == "servicio_postventa":

            return {
                "accion": "canalizar_postventa",
                "mensaje": (
                    "🔧 Su solicitud será canalizada "
                    "al área de soporte técnico."
                )
            }

        # -------------------------
        # GARANTÍA
        # -------------------------

        if intencion == "garantia":

            return {
                "accion": "atender_garantia",
                "mensaje": (
                    "📄 Su solicitud de garantía "
                    "será atendida por el equipo correspondiente."
                )
            }

        # -------------------------
        # INCIDENCIA
        # -------------------------

        if intencion == "incidencia":

            return {
                "accion": "registrar_incidencia",
                "mensaje": (
                    "⚠️ La incidencia ha sido registrada "
                    "para seguimiento."
                )
            }

        # -------------------------
        # QUEJA
        # -------------------------

        if intencion == "queja":

            return {
                "accion": "registrar_queja",
                "mensaje": (
                    "📋 La queja ha sido registrada "
                    "y será revisada por un responsable."
                )
            }

        # -------------------------
        # DESCONOCIDA
        # -------------------------

        return {
            "accion": "desconocida",
            "mensaje": (
                "No logré comprender la solicitud. "
                "¿Podría reformularla?"
            )
        }


if __name__ == "__main__":

    agente = AgenteHibrido()

    resultado = agente.decidir(
        intencion="ventas"
    )

    print(resultado)