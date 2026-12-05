class MedicionAgua:

    def __init__(
        self,
        fecha: str,
        temperatura: float,
        ph: float,
        oxigeno: float,
        turbidez: float,
    ):
        self.fecha = fecha
        self._temperatura = temperatura
        self.__ph = ph
        self.__oxigeno = oxigeno
        self.turbidez = turbidez

    def get_ph(self) -> float:
        return self.__ph

    def get_oxigeno(self) -> float:
        return self.__oxigeno

    def set_ph(self, ph: float) -> None:
        self.__ph = ph

    def set_oxigeno(self, oxigeno: float) -> None:
        self.__oxigeno = oxigeno

    def mostrar_informacion(self) -> None:
        print(f"Fecha: {self.fecha}")
        print(f"Temperatura: {self._temperatura} °C")
        print(f"pH: {self.__ph}")
        print(f"Oxígeno disuelto: {self.__oxigeno} mg/L")
        print(f"Turbidez: {self.turbidez} NTU")

    def validar_rangos(self) -> bool:
        ph_valido = 6.5 <= self.__ph <= 8.5
        temp_valida = 0 <= self._temperatura <= 35
        oxigeno_valido = self.__oxigeno >= 5
        turbidez_valida = 0 <= self.turbidez <= 10

        return ph_valido and temp_valida and oxigeno_valido and turbidez_valida
