class CuerpoAgua:

    def __init__(self, nombre: str, ubicacion: str, tipo: str):
        self.nombre = nombre  # Público
        self._ubicacion = ubicacion  # Protegido
        self.__tipo = tipo  # Privado

    # Getter para acceder al atributo privado desde clases hijas o el exterior
    def get_tipo(self) -> str:
        return self.__tipo

    def mostrar_informacion(self) -> None:
        print(f"Nombre: {self.nombre}")
        print(f"Ubicación: {self._ubicacion}")
        print(f"Tipo: {self.__tipo}")

    def evaluar_estado(self) -> None:
        print(
            f"Evaluando el estado general del cuerpo de agua '{self.nombre}'..."
        )


class Laguna(CuerpoAgua):

    def __init__(
        self,
        nombre: str,
        ubicacion: str,
        profundidad: float,
        numero_puntos_muestreo: int,
    ):
        # Reutilización del constructor de la clase padre
        super().__init__(nombre, ubicacion, tipo="Laguna")
        self.profundidad = profundidad  # Público
        self.numero_puntos_muestreo = numero_puntos_muestreo  # Público

    # Método para mostrar información específica de la laguna
    def mostrar_informacion_laguna(self) -> None:
        # Demuestra acceso directo a atributos públicos (nombre) y protegidos (_ubicacion) heredados,
        # mientras que el atributo privado (__tipo) requiere usar el método get_tipo()
        print(f"Laguna: {self.nombre}")
        print(f"Ubicación: {self._ubicacion}")
        print(f"Tipo de cuerpo de agua: {self.get_tipo()}")
        print(f"Profundidad: {self.profundidad} m")
        print(f"Puntos de muestreo: {self.numero_puntos_muestreo}")

    # Sobrescritura del método evaluar_estado()
    def evaluar_estado(self) -> None:
        if self.numero_puntos_muestreo >= 3 and self.profundidad > 1.5:
            print(
                f"Estado de la laguna '{self.nombre}': Monitoreo óptimo"
                f" ({self.numero_puntos_muestreo} puntos y"
                f" {self.profundidad} m de profundidad)."
            )
        else:
            print(
                f"Estado de la laguna '{self.nombre}': Requiere ampliar puntos"
                " de muestreo o revisión de nivel."
            )
