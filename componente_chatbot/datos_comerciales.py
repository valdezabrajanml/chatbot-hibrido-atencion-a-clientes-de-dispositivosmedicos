# FASE 1: CATEGORÍAS COMERCIALES

# Las categorías permiten identificar el área de negocio
# relacionada con la solicitud del cliente.

CATEGORIAS = {
    "ortopedia": "Ortopedia",
    "endoscopia": "Endoscopia",
    "neurocirugia": "Neurocirugía",
    "equipo_medico": "Equipo Médico"
}


# FASE 2: VENDEDORES POR CATEGORÍA Y ZONA

# Cada categoría contiene un vendedor para las zonas
# Norte, Centro y Sur.

VENDEDORES = {
    "ortopedia": {
        "norte": {
            "nombre": "Vendedor 1",
            "correo": "vendedor1ortopedia@gmail.com"
        },
        "centro": {
            "nombre": "Vendedor 2",
            "correo": "vendedor2ortopedia@gmail.com"
        },
        "sur": {
            "nombre": "Vendedor 3",
            "correo": "vendedor3ortopedia@gmail.com"
        }
    },

    "endoscopia": {
        "norte": {
            "nombre": "Vendedor 1",
            "correo": "vendedor1endoscopia@gmail.com"
        },
        "centro": {
            "nombre": "Vendedor 2",
            "correo": "vendedor2endoscopia@gmail.com"
        },
        "sur": {
            "nombre": "Vendedor 3",
            "correo": "vendedor3endoscopia@gmail.com"
        }
    },

    "neurocirugia": {
        "norte": {
            "nombre": "Vendedor 1",
            "correo": "vendedor1neurocirugia@gmail.com"
        },
        "centro": {
            "nombre": "Vendedor 2",
            "correo": "vendedor2neurocirugia@gmail.com"
        },
        "sur": {
            "nombre": "Vendedor 3",
            "correo": "vendedor3neurocirugia@gmail.com"
        }
    },

    "equipo_medico": {
        "norte": {
            "nombre": "Vendedor 1",
            "correo": "vendedor1equipomedico@gmail.com"
        },
        "centro": {
            "nombre": "Vendedor 2",
            "correo": "vendedor2equipomedico@gmail.com"
        },
        "sur": {
            "nombre": "Vendedor 3",
            "correo": "vendedor3equipomedico@gmail.com"
        }
    }
}


# FASE 3: CONTACTOS DE ATENCIÓN

# Estos datos se utilizan para canalizar solicitudes de postventa,
# proveedores, garantías, incidencias y quejas.

CORREO_POSTVENTA = "serviciopostventa@gmail.com"

CORREO_ALTA_PROVEEDOR = "altaproveedor@gmail.com"

PAGINA_GARANTIAS = "www.garantiaequipomedico.com"

PAGINA_QUEJAS = "www.quejas.com"