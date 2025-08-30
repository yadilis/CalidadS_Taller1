from abc import ABC, abstractmethod


class HistoriaClinica(ABC):
    @abstractmethod
    def leer (self):
        pass


class HistoriaClinicaReal(HistoriaClinica):
    def __init__(self, paciente, datos):
        self.paciente = paciente
        self.datos = datos

    def leer(self):
        print(f"Historia clínica de {self.paciente}: {self.datos}")


class ProxyHistoriaClinica(HistoriaClinica):
    def __init__(self, paciente, datos, usuario, rol):
        self.usuario = usuario
        self.rol = rol
        self.historia_real = HistoriaClinicaReal(paciente, datos)

    def leer(self):
        if self.rol == "doctor":
            self.historia_real.leer()
        else:
            print(f"Acceso denegado. El usuario '{self.usuario}' con rol '{self.rol}' no puede ver historias clínicas.")

historia1 = ProxyHistoriaClinica("Juan Pérez", "Alergia a la penicilina, presión alta", "Dr. Ramírez", "doctor")
historia1.leer()

print()

historia2 = ProxyHistoriaClinica("Juan Pérez", "Alergia a la penicilina, presión alta", "Carlos", "recepcionista")
historia2.leer()
