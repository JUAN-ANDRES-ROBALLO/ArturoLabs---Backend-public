from datetime import date

class ControlDeSalud:
    def __init__(self, id_nino: int, fecha: date, edad: int, peso: float, talla_cm: float, pc_cm: float,
                 alimentacion_pd: bool, alimentacion_ppl: bool, hierro_vit_d: bool,
                 fecha_prox_consulta: date, circ_cintura_cm: float, imc: float, pas: float, pad: float):
        
        self._id_nino = id_nino
        self._fecha = fecha
        self._edad = edad
        self._peso = peso or "0"
        self._talla_cm = talla_cm or "#0.0"
        self._pc_cm = pc_cm
        self._alimentacion_pd = alimentacion_pd
        self._alimentacion_ppl = alimentacion_ppl
        self._hierro_vit_d = hierro_vit_d
        self._fecha_prox_consulta = fecha_prox_consulta
        self._circ_cintura_cm = circ_cintura_cm
        self._imc = imc
        self._pas = pas
        self._pad = pad

    # Getters
    def get_id_nino(self):
        return self._id_nino
    
    def get_fecha(self):
        return self._fecha

    def get_edad(self):
        return self._edad

    def get_peso(self):
        return self._peso

    def get_talla_cm(self):
        return self._talla_cm

    def get_pc_cm(self):
        return self._pc_cm

    def get_alimentacion_pd(self):
        return self._alimentacion_pd

    def get_alimentacion_ppl(self):
        return self._alimentacion_ppl

    def get_hierro_vit_d(self):
        return self._hierro_vit_d

    def get_fecha_prox_consulta(self):
        return self._fecha_prox_consulta

    def get_circ_cintura_cm(self):
        return self._circ_cintura_cm

    def get_imc(self):
        return self._imc

    def get_pas(self):
        return self._pas

    def get_pad(self):
        return self._pad

    # Setters
    def set_id_nino(self, id_nino: int):
        self._id_nino = id_nino

    def set_fecha(self, fecha: date):
        self._fecha = fecha

    def set_edad(self, edad: int):
        self._edad = edad

    def set_peso(self, peso: float):
        self._peso = peso

    def set_talla_cm(self, talla_cm: float):
        self._talla_cm = talla_cm

    def set_pc_cm(self, pc_cm: float):
        self._pc_cm = pc_cm

    def set_alimentacion_pd(self, alimentacion_pd: bool):
        self._alimentacion_pd = alimentacion_pd

    def set_alimentacion_ppl(self, alimentacion_ppl: bool):
        self._alimentacion_ppl = alimentacion_ppl

    def set_hierro_vit_d(self, hierro_vit_d: bool):
        self._hierro_vit_d = hierro_vit_d

    def set_fecha_prox_consulta(self, fecha_prox_consulta: date):
        self._fecha_prox_consulta = fecha_prox_consulta

    def set_circ_cintura_cm(self, circ_cintura_cm: float):
        self._circ_cintura_cm = circ_cintura_cm

    def set_imc(self, imc: float):
        self._imc = imc

    def set_pas(self, pas: float):
        self._pas = pas

    def set_pad(self, pad: float):
        self._pad = pad


    def to_dict(self):
        return {
            "id_nino": self._id_nino,
            "fecha": self._fecha.isoformat() if isinstance(self._fecha, date) else self._fecha,
            "edad": self._edad,
            "peso": self._peso,
            "talla": self._talla_cm,
            "pc": self._pc_cm,
            "alimentacion_pd": self._alimentacion_pd,
            "alimentacion_ppl": self._alimentacion_ppl,
            "hierro_vit_d": self._hierro_vit_d,
            "fecha_proxima_consulta": self._fecha_prox_consulta.isoformat() if isinstance(self._fecha_prox_consulta, date) else self._fecha_prox_consulta,
            "circunferencia_cintura": self._circ_cintura_cm,
            "imc": self._imc,
            "pas": self._pas,
            "pad": self._pad
        }