import logging
from pathlib import Path

from flask import Flask
from flask import jsonify
from flask import request

from agente.agente_hibrido import AgenteHibrido

from componente_chatbot.clasificadordetexto import (
    predecir_intencion
)

from componente_visual.clasificar_imagen import (
    clasificar_equipo
)

# FLASK


app = Flask(__name__)

# LOGS

Path("logs").mkdir(
    exist_ok=True
)

logger = logging.getLogger(
    "sistema_inteligente"
)

logger.setLevel(
    logging.INFO
)

handler = logging.FileHandler(
    "logs/sistema.log",
    encoding="utf-8"
)

formatter = logging.Formatter(
    "%(asctime)s - %(levelname)s - %(message)s"
)

handler.setFormatter(
    formatter
)

if not logger.handlers:
    logger.addHandler(
        handler
    )

# ==================================================
# AGENTE
# ==================================================

agente = AgenteHibrido()

# ==================================================
# RUTA PRINCIPAL
# ==================================================

@app.route("/")
def inicio():
    
    return jsonify(
        {
            "estado": "ok",
            "mensaje": (
                "API Sistema Inteligente "
                "Equipos Médicos"
            )
        }
    )

# ==================================================
# HEALTH CHECK
# ==================================================

@app.route("/health")
def health():

    return jsonify(
        {
            "status": "healthy"
        }
    )

# ==================================================
# CHATBOT NLP
# ==================================================

@app.route(
    "/chat",
    methods=["POST"]
)
def chat():

    try:

        datos = request.get_json()

        mensaje = datos.get(
            "mensaje",
            ""
        )

        logger.info(
            f"Consulta recibida: {mensaje}"
        )

        intencion = predecir_intencion(
            mensaje
        )

        print("MENSAJE:")
        print(mensaje)

        print("INTENCION:")
        print(intencion)
        
        print("=" * 50)
        print("MENSAJE:")
        print(mensaje)
        print()

        print("INTENCION DETECTADA:")
        print(intencion)
        print("=" * 50)

        print("MENSAJE:")
        print(mensaje)

        print("INTENCION:")
        print(intencion)

        logger.info(
            f"Intención detectada: {intencion}"

        )

        return jsonify(
            {
                "mensaje": mensaje,
                "intencion": intencion
            }
        )

    except Exception as error:

        logger.error(
            f"Error NLP: {error}"
        )

        return jsonify(
            {
                "error": str(error)
            }
        ), 500

# ==================================================
# AGENTE INTELIGENTE
# ==================================================

@app.route(
    "/decision",
    methods=["POST"]
)
def decision():

    try:

        datos = request.get_json()

        resultado = agente.decidir(
    intencion=datos.get("intencion"),
    mensaje=datos.get("mensaje"),
    cliente=datos.get("cliente"),
    categoria=datos.get("categoria"),
    zona=datos.get("zona"),
    certificado=datos.get("certificado")

   
    )
        
            

        print("RESULTADO AGENTE:")
        print(resultado)



        

        logger.info(
            f"Decisión generada: {resultado}"
        )

        return jsonify(
            resultado
        )

    except Exception as error:

        logger.error(
            f"Error Agente: {error}"
        )

        return jsonify(
            {
                "error": str(error)
            }
        ), 500

# ==================================================
# CLASIFICADOR VISUAL
# ==================================================

@app.route(
    "/clasificar_imagen",
    methods=["POST"]
)
def clasificar_imagen():

    try:

        datos = request.get_json()

        ruta_imagen = datos.get(
            "ruta_imagen"
        )

        resultado = clasificar_equipo(
            ruta_imagen
        )

        logger.info(
            f"Equipo identificado: "
            f"{resultado['nombre']}"
        )

        return jsonify(
            resultado
        )

    except Exception as error:

        logger.error(
            f"Error Visual: {error}"
        )

        return jsonify(
            {
                "error": str(error)
            }
        ), 500

# ==================================================
# EJECUCIÓN
# ==================================================

if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )