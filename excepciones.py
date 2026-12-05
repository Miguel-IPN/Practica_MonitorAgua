class ErrorMedicion(Exception):
    """Excepción base para errores relacionados con las mediciones."""

    def __init__(
        self, mensaje: str = "Ocurrió un error general en la medición."
    ):
        super().__init__(mensaje)


class ValorFueraDeRango(ErrorMedicion):
    """Se lanza cuando un parámetro ambiental tiene un valor no permitido."""

    def __init__(
        self, parametro: str, valor: float, rango_permitido: str = ""
    ):
        detalle_rango = (
            f" (rango permitido: {rango_permitido})" if rango_permitido else ""
        )
        mensaje = (
            f"Valor fuera de rango para '{parametro}': {valor}{detalle_rango}."
        )
        super().__init__(mensaje)


class ErrorRegistro(ErrorMedicion):
    """Se lanza al intentar realizar una operación incorrecta sobre el registro."""

    def __init__(
        self, mensaje: str = "Operación inválida en el registro de mediciones."
    ):
        super().__init__(mensaje)
