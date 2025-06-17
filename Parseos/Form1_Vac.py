from datetime import date

class Vacunas:
    def __init__(self, id_nino: int, bcg: bool, pentavalente: bool, polio: bool, sarampion_rubeola_paperas: bool,
                 varicela: bool, neumococo_13_v: bool, hepatitis_a: bool, triple_bacteriana_dpt: bool,
                 triple_bacteriana_acelular_dpat: bool, vph: bool, anti_influenza: bool,
                 edad_meses: int, edad_anios: int):
        self._id_nino = id_nino
        self._bcg = bcg
        self._pentavalente = pentavalente
        self._polio = polio
        self._sarampion_rubeola_paperas = sarampion_rubeola_paperas
        self._varicela = varicela
        self._neumococo_13_v = neumococo_13_v
        self._hepatitis_a = hepatitis_a
        self._triple_bacteriana_dpt = triple_bacteriana_dpt
        self._triple_bacteriana_acelular_dpat = triple_bacteriana_acelular_dpat
        self._vph = vph
        self._anti_influenza = anti_influenza
        self._edad_meses = edad_meses
        self._edad_anios = edad_anios

    # Getters
    def get_id_nino(self):
        return self._id_nino
    
    def get_bcg(self):
        return self._bcg

    def get_pentavalente(self):
        return self._pentavalente

    def get_polio(self):
        return self._polio

    def get_sarampion_rubeola_paperas(self):
        return self._sarampion_rubeola_paperas

    def get_varicela(self):
        return self._varicela

    def get_neumococo_13_v(self):
        return self._neumococo_13_v

    def get_hepatitis_a(self):
        return self._hepatitis_a

    def get_triple_bacteriana_dpt(self):
        return self._triple_bacteriana_dpt

    def get_triple_bacteriana_acelular_dpat(self):
        return self._triple_bacteriana_acelular_dpat

    def get_vph(self):
        return self._vph

    def get_anti_influenza(self):
        return self._anti_influenza

    def get_edad_meses(self):
        return self._edad_meses

    def get_edad_anios(self):
        return self._edad_anios

    # Setters
    def set_id_nino(self, id_nino: int):
        self._id_nino = id_nino

    def set_bcg(self, bcg: bool):
        self._bcg = bcg

    def set_pentavalente(self, pentavalente: bool):
        self._pentavalente = pentavalente

    def set_polio(self, polio: bool):
        self._polio = polio

    def set_sarampion_rubeola_paperas(self, sarampion_rubeola_paperas: bool):
        self._sarampion_rubeola_paperas = sarampion_rubeola_paperas

    def set_varicela(self, varicela: bool):
        self._varicela = varicela

    def set_neumococo_13_v(self, neumococo_13_v: bool):
        self._neumococo_13_v = neumococo_13_v

    def set_hepatitis_a(self, hepatitis_a: bool):
        self._hepatitis_a = hepatitis_a

    def set_triple_bacteriana_dpt(self, triple_bacteriana_dpt: bool):
        self._triple_bacteriana_dpt = triple_bacteriana_dpt

    def set_triple_bacteriana_acelular_dpat(self, triple_bacteriana_acelular_dpat: bool):
        self._triple_bacteriana_acelular_dpat = triple_bacteriana_acelular_dpat

    def set_vph(self, vph: bool):
        self._vph = vph

    def set_anti_influenza(self, anti_influenza: bool):
        self._anti_influenza = anti_influenza

    def set_edad_meses(self, edad_meses: int):
        self._edad_meses = edad_meses

    def set_edad_anios(self, edad_anios: int):
        self._edad_anios = edad_anios

    def to_dict(self):
        return {
            "id_nino": self._id_nino,
            "bcg": self._bcg,
            "pentavalente": self._pentavalente,
            "polio": self._polio,
            "srp": self._sarampion_rubeola_paperas,
            "varicela": self._varicela,
            "neumococo_13v": self._neumococo_13_v,
            "hepatitis_a": self._hepatitis_a,
            "triple_bacteriana_dpt": self._triple_bacteriana_dpt,
            "triple_bacteriana_dp_at": self._triple_bacteriana_acelular_dpat,
            "vph": self._vph,
            "anti_influenza": self._anti_influenza,
            "edad_meses": self._edad_meses,
            "edad_anios": self._edad_anios
        }