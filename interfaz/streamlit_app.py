import tempfile

import requests
import streamlit as st

API_URL = "https://executed-morrison-utilization-larry.trycloudflare.com"

st.set_page_config(
    page_title="Sistema Inteligente de Atención",
    page_icon="🏥",
    layout="wide"
)

st.title(
    "🏥 Sistema Inteligente de Atención de Equipos Médicos"
)
with st.sidebar:

    st.header(
        "Conversación"
    )

    if st.button(
        "🔄 Nueva conversación"
    ):

        st.session_state.estado_chat = "inicio"
        st.session_state.cliente = None
        st.session_state.categoria = None
        st.session_state.zona = None
        st.session_state.intencion = None

        st.session_state.historial = []

        st.rerun()
st.markdown(
    """
    Plataforma que integra:

    - Procesamiento de Lenguaje Natural (NLP)
    - Clasificación Visual de Equipos Médicos
    - Agente Inteligente Híbrido
    """
)

tab_chat, tab_visual = st.tabs(
    [
        "💬 Asistente Inteligente",
        "🖼️ Clasificar Equipo"
    ]
)

if "estado_chat" not in st.session_state:

    st.session_state.estado_chat = "inicio"

if "cliente" not in st.session_state:

    st.session_state.cliente = None

if "categoria" not in st.session_state:

    st.session_state.categoria = None

if "zona" not in st.session_state:

    st.session_state.zona = None
if "institucion" not in st.session_state:
    st.session_state.institucion = None

if "contacto" not in st.session_state:
    st.session_state.contacto = None

if "correo" not in st.session_state:
    st.session_state.correo = None

if "telefono" not in st.session_state:
    st.session_state.telefono = None

if "equipo_interes" not in st.session_state:
    st.session_state.equipo_interes = None
    
if "intencion" not in st.session_state:

    st.session_state.intencion = None

if "historial" not in st.session_state:

    st.session_state.historial = []    

if len(st.session_state.historial) == 0:

    st.session_state.historial.append(
        {
            "autor": "assistant",
            "texto": (
                "👋 Bienvenido al Sistema Inteligente de Atención de Equipos Médicos.\n\n"

"Soy un asistente virtual que puede ayudarte con:\n\n"

"✅ Ventas de equipos médicos\n"
"✅ Identificación de equipos mediante imágenes\n"
"✅ Servicio postventa\n"
"✅ Garantías\n"
"✅ Incidencias técnicas\n"
"✅ Quejas y reclamaciones\n"
"✅ Información general\n\n"

"Escribe tu consulta y te guiaré paso a paso.\n\n"

"¿En qué puedo ayudarte hoy?"
            )
        }
    )
# CHATBOT NLP

with tab_chat:

    st.header(
        "💬 Asistente Inteligente"
    )

    for mensaje in st.session_state.historial:

        st.chat_message(
            mensaje["autor"]
        ).write(
            mensaje["texto"]
        )

    consulta = st.chat_input(
        "Escribe tu consulta..."
    )

    if consulta:

        st.session_state.historial.append(
            {
                "autor": "user",
                "texto": consulta
            }
        )

        texto = consulta.lower()

        # ----------------------------------
        # INICIO
        # ----------------------------------

        if st.session_state.estado_chat == "inicio":

            respuesta_chat = requests.post(
                f"{API_URL}/chat",
                json={
                    "mensaje": consulta
                }
            )

            datos_chat = respuesta_chat.json()

            intencion = datos_chat[
                "intencion"
            ]

            st.session_state.intencion = (
                intencion
            )

            respuesta_agente = requests.post(
                f"{API_URL}/decision",
                json={
                    "intencion": intencion,
                     "mensaje": consulta
                }
            )

            datos_agente = (
                respuesta_agente.json()
            )

            accion = (
                datos_agente["accion"]
            )

        

            if accion == "solicitar_cliente":
                    
                respuesta = (
                     "🏥 Con gusto le ayudaré con su solicitud de compra.\n\n"
                     "Para comenzar indique el nombre de la institución."
                )   
                st.session_state.estado_chat = ( "esperando_institucion"
                )
                                            

            elif accion == "solicitar_imagen":

                respuesta = (
                    "🖼️ Por favor vaya a la pestaña "
                    "'Clasificar Equipo' y cargue una imagen."
                )

            elif accion == "solicitar_zona":

                respuesta = (
                    "¿En qué zona se encuentra?\n\n"
                    "- norte\n"
                    "- centro\n"
                    "- sur"
                )

                st.session_state.estado_chat = (
                    "esperando_zona"
                )

            else:

                respuesta = datos_agente.get(
                    "mensaje",
                    "No pude determinar la acción."
                )


 # CLIENTE
        elif st.session_state.estado_chat == "esperando_institucion":
            st.session_state.institucion = consulta
            respuesta = (
                        "Indique el nombre de la persona de contacto."
            )

            st.session_state.estado_chat = "esperando_contacto"

        elif st.session_state.estado_chat == "esperando_contacto":
            st.session_state.contacto = consulta
            respuesta = (
                 "Ingrese un correo electrónico de contacto."
            )
            st.session_state.estado_chat = "esperando_correo"


        elif st.session_state.estado_chat == "esperando_correo":
            st.session_state.correo = consulta
            respuesta = (
                         "Ingrese un teléfono de contacto."
            )

            st.session_state.estado_chat = "esperando_telefono"


        elif st.session_state.estado_chat == "esperando_telefono":

            st.session_state.telefono = consulta
            respuesta = (
                  "¿Es usted hospital, médico o proveedor?"
            )
            st.session_state.estado_chat = "esperando_cliente"
        elif (  st.session_state.estado_chat == "esperando_cliente"
             ):

            st.session_state.cliente = texto

            respuesta = (
                "¿Qué categoría le interesa?\n\n"
                "- ortopedia\n"
                "- endoscopia\n"
                "- neurocirugia"
            )

            st.session_state.estado_chat = (
                "esperando_categoria"
            )

        # ----------------------------------
        # CATEGORIA
        # ----------------------------------

        elif (
            st.session_state.estado_chat
            == "esperando_categoria"
        ):

            st.session_state.categoria = texto

            respuesta = (
                "¿En qué zona se encuentra?\n\n"
                "- norte\n"
                "- centro\n"
                "- sur"
            )

            st.session_state.estado_chat = (
                "esperando_zona"
            )

        # ----------------------------------
        # ZONA
        # ----------------------------------

        elif (
            st.session_state.estado_chat
            == "esperando_zona"
        ):

            st.session_state.zona = texto

            respuesta_agente = requests.post(
                f"{API_URL}/decision",
                json={
                    "intencion":
                        st.session_state.intencion,
                    "cliente":
                        st.session_state.cliente,
                    "categoria":
                        st.session_state.categoria,
                    "zona":
                        st.session_state.zona
                }
            )

            datos_agente = (
                respuesta_agente.json()
            )

            respuesta = (
                datos_agente.get(
                    "mensaje",
                    "Solicitud procesada."
                )
                + "\n\n¿Necesitas ayuda con algo más?"
            )

            st.session_state.estado_chat = (
                "inicio"
            )

            st.session_state.cliente = None
            st.session_state.categoria = None
            st.session_state.zona = None

        st.session_state.historial.append(
            {
                "autor": "assistant",
                "texto": respuesta
            }
        )

        st.rerun()


with tab_visual:

    st.header(
        "Identificación de Equipos Médicos"
    )

    col1, col2 = st.columns(2)

    with col1:

        cliente_visual = st.selectbox(
            "Tipo de cliente",
            [
                "hospital",
                "medico",
                "proveedor"
            ],
            key="cliente_visual"
        )

    with col2:

        zona_visual = st.selectbox(
            "Zona",
            [
                "norte",
                "centro",
                "sur"
            ],
            key="zona_visual"
        )

    imagen = st.file_uploader(
        "Selecciona una imagen",
        type=["jpg", "jpeg", "png"]
    )

    if imagen is not None:

        st.image(
            imagen,
            caption="Imagen cargada",
            use_container_width=True
        )
        if st.button(
            "Clasificar Equipo"
        ):

            try:

                with tempfile.NamedTemporaryFile(
                    delete=False,
                    suffix=".jpg"
                ) as archivo_temp:

                    archivo_temp.write(
                        imagen.read()
                    )

                    ruta_imagen = (
                        archivo_temp.name
                    )

                # ===================================
                # CLASIFICADOR VISUAL
                # ===================================

                respuesta = requests.post(
                    f"{API_URL}/clasificar_imagen",
                    json={
                        "ruta_imagen": ruta_imagen
                    }
                )

                datos = respuesta.json()

                categoria_detectada = datos[
                    "categoria"
                ]

                st.success(
                    f"Equipo identificado: "
                    f"{datos['nombre']}"
                )

                st.metric(
                    label="Confianza",
                    value=f"{datos['confianza']:.2%}"
                )

                st.write(
                    f"**Categoría:** "
                    f"{categoria_detectada}"
                )

                st.write(
                    f"**Descripción:** "
                    f"{datos['descripcion']}"
                )

                st.write(
                    "**Probabilidades por clase**"
                )

                st.json(
                    datos["probabilidades"]
                )

                # AGENTE AUTOMÁTICO

                st.divider()

                st.subheader(
                    "🤖 Decisión Automática"
                )

                respuesta_agente = requests.post(
                    f"{API_URL}/decision",
                    json={
                        "intencion": "ventas",
                        "cliente": cliente_visual,
                        "categoria": categoria_detectada,
                        "zona": zona_visual
                    }
                )

                datos_agente = (
                    respuesta_agente.json()
                )

                st.success(
                    f"Acción recomendada: "
                    f"{datos_agente['accion']}"
                )

                st.json(
                    datos_agente
                )

            except Exception as error:

                st.error(
                    f"Error: {error}"
                )


# PIE DE PÁGINA

st.divider()

st.caption(
    "Proyecto de Maestría | Sistema Inteligente "
    "Multimodal para Atención de Clientes y "
    "Clasificación de Equipos Médicos"
)