# FASE 1: INFORMACIÓN DE LOS EQUIPOS

# Cada clase utilizada por el modelo visual contiene el nombre
# del equipo, una descripción general y su categoría comercial.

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


# FASE 2: CONSULTA DE INFORMACIÓN

# Esta función recibe la clase predicha por el modelo y devuelve
# la información que posteriormente mostrará el chatbot.

def obtener_informacion_equipo(clase):
    return INFORMACION_EQUIPOS.get(clase)


# FASE 3: PRUEBA DEL MÓDULO

# La prueba permite verificar que los datos están disponibles
# antes de comenzar el entrenamiento del modelo visual.

if __name__ == "__main__":
    for clase, informacion in INFORMACION_EQUIPOS.items():
        print("\nClase:", clase)
        print("Nombre:", informacion["nombre"])
        print("Descripción:", informacion["descripcion"])
        print("Categoría:", informacion["categoria"])