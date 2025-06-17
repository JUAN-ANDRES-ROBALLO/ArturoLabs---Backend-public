from datetime import date

class Embarazo:
    def __init__(self, id_nino: int, embarazo_multiple: bool, num_controles_prenatales: int,
                 its: bool, resultado: str, tratamiento: str, tp_vaginal: bool,
                 tp_cesarea: bool, tp_institucional: bool, otro_tipo_parto: str,
                 acompanamiento_parto: bool, nombre_acompanante: str, apellido_acompanante: str,
                 edad_gestacional_semanas: int, peso_al_nacer_gramos: float):
        self._id_nino = id_nino
        self._embarazo_multiple = embarazo_multiple
        self._num_controles_prenatales = num_controles_prenatales
        self._its = its
        self._resultado = resultado or "#N/A"
        self._tratamiento = tratamiento or "#N/A"
        self._tp_vaginal = tp_vaginal
        self._tp_cesarea = tp_cesarea
        self._tp_institucional = tp_institucional
        self._otro_tipo_parto = otro_tipo_parto or "#N/A"
        self._acompanamiento_parto = acompanamiento_parto
        self._nombre_acompanante = nombre_acompanante or "#N/A"
        self._apellido_acompanante = apellido_acompanante or "#N/A"
        self._edad_gestacional_semanas = edad_gestacional_semanas
        self._peso_al_nacer_gramos = peso_al_nacer_gramos

    # Getters
    def get_id_nino(self):
        return self._id_nino

    def get_embarazo_multiple(self):
        return self._embarazo_multiple

    def get_num_controles_prenatales(self):
        return self._num_controles_prenatales

    def get_its(self):
        return self._its

    def get_resultado(self):
        return self._resultado

    def get_tratamiento(self):
        return self._tratamiento

    def get_tp_vaginal(self):
        return self._tp_vaginal

    def get_tp_cesarea(self):
        return self._tp_cesarea

    def get_tp_institucional(self):
        return self._tp_institucional

    def get_otro_tipo_parto(self):
        return self._otro_tipo_parto

    def get_acompanamiento_parto(self):
        return self._acompanamiento_parto

    def get_nombre_acompanante(self):
        return self._nombre_acompanante

    def get_apellido_acompanante(self):
        return self._apellido_acompanante

    def get_edad_gestacional_semanas(self):
        return self._edad_gestacional_semanas

    def get_peso_al_nacer_gramos(self):
        return self._peso_al_nacer_gramos

    # Setters
    def set_id_nino(self, id_nino: int):
        self._id_nino = id_nino

    def set_embarazo_multiple(self, embarazo_multiple: bool):
        self._embarazo_multiple = embarazo_multiple

    def set_num_controles_prenatales(self, num_controles_prenatales: int):
        self._num_controles_prenatales = num_controles_prenatales

    def set_its(self, its: bool):
        self._its = its

    def set_resultado(self, resultado: str):
        self._resultado = resultado

    def set_tratamiento(self, tratamiento: str):
        self._tratamiento = tratamiento

    def set_tp_vaginal(self, tp_vaginal: bool):
        self._tp_vaginal = tp_vaginal

    def set_tp_cesarea(self, tp_cesarea: bool):
        self._tp_cesarea = tp_cesarea

    def set_tp_institucional(self, tp_institucional: bool):
        self._tp_institucional = tp_institucional

    def set_otro_tipo_parto(self, otro_tipo_parto: str):
        self._otro_tipo_parto = otro_tipo_parto

    def set_acompanamiento_parto(self, acompanamiento_parto: bool):
        self._acompanamiento_parto = acompanamiento_parto

    def set_nombre_acompanante(self, nombre_acompanante: str):
        self._nombre_acompanante = nombre_acompanante

    def set_apellido_acompanante(self, apellido_acompanante: str):
        self._apellido_acompanante = apellido_acompanante

    def set_edad_gestacional_semanas(self, edad_gestacional_semanas: int):
        self._edad_gestacional_semanas = edad_gestacional_semanas

    def set_peso_al_nacer_gramos(self, peso_al_nacer_gramos: float):
        self._peso_al_nacer_gramos = peso_al_nacer_gramos

    def to_dict(self):
        return {
            "id_nino": self._id_nino,
            "embarazo_multiple": self._embarazo_multiple,
            "num_controles_prenatales": self._num_controles_prenatales,
            "its": self._its,
            "resultado": self._resultado,
            "tratamiento": self._tratamiento,
            "tp_vaginal": self._tp_vaginal,
            "tp_cesarea": self._tp_cesarea,
            "tp_institucional": self._tp_institucional,
            "otro_tipo_parto": self._otro_tipo_parto,
            "acompanamiento_parto": self._acompanamiento_parto,
            "nombre_acompanante": self._nombre_acompanante,
            "apellido_acompanante": self._apellido_acompanante,
            "edad_gestacional_semanas": self._edad_gestacional_semanas,
            "peso_al_nacer_gramos": self._peso_al_nacer_gramos
        }