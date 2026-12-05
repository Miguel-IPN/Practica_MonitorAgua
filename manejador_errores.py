from excepciones import ErrorMedicion, ErrorRegistro, ValorFueraDeRango


def validar_parametros_medicion(
    temperatura: float, ph: float, oxigeno: float, turbidez: float
) -> None:
    """Valida los parámetros ambientales y lanza ValorFueraDeRango si alguno es inválido."""
    if not (0 <= temperatura <= 35):
        raise ValorFueraDeRango("Temperatura", temperatura, "0 a 35 °C")
    if not (6.5 <= ph <= 8.5):
        raise ValorFueraDeRango("pH", ph, "6.5 a 8.5")
    if oxigeno < 5:
        raise ValorFueraDeRango("Oxígeno disuelto", oxigeno, ">= 5 mg/L")
    if not (0 <= turbidez <= 10):
        raise ValorFueraDeRango("Turbidez", turbidez, "0 a 10 NTU")


def verificar_registro_disponible(registro: list) -> None:
    """Verifica que existan mediciones antes de consultarlas; de lo contrario lanza ErrorRegistro."""
    if not registro:
        raise ErrorRegistro(
            "No es posible consultar: todavía no existe ninguna medición"
            " registrada."
        )


def ejecutar_operacion_segura(funcion, *args, **kwargs):
    """Gestiona los errores producidos en el sistema identificando el tipo de excepción

    y evitando que el programa termine inesperadamente.
    """
    try:
        return funcion(*args, **kwargs)
    except ValorFueraDeRango as error:
        print(f"[ERROR DE VALIDACIÓN - {type(error).__name__}]: {error}")
    except ErrorRegistro as error:
        print(f"[ERROR DE REGISTRO - {type(error).__name__}]: {error}")
    except ErrorMedicion as error:
        print(f"[ERROR DE MEDICIÓN - {type(error).__name__}]: {error}")
    except ValueError as error:
        print(
            "[ERROR DE TIPO DE DATO - ValueError]: Se esperaba un valor"
            f" numérico válido. ({error})"
        )
    except Exception as error:
        print(f"[ERROR INESPERADO - {type(error).__name__}]: {error}")
    return None


# Bloque de prueba con los 4 ejemplos solicitados en la actividad
if __name__ == "__main__":
    registro_mediciones = []

    print("--- Prueba 1: Registrar un pH de 15 ---")
    ejecutar_operacion_segura(validar_parametros_medicion, 20.0, 15.0, 6.0, 3.0)

    print("\n--- Prueba 2: Introducir una temperatura negativa ---")
    ejecutar_operacion_segura(
        validar_parametros_medicion, -5.0, 7.0, 6.0, 3.0
    )

    print("\n--- Prueba 3: Registrar un valor de turbidez negativo ---")
    ejecutar_operacion_segura(
        validar_parametros_medicion, 20.0, 7.0, 6.0, -2.5
    )

    print(
        "\n--- Prueba 4: Consultar una medición cuando todavía no existe"
        " ninguna ---"
    )
    ejecutar_operacion_segura(
        verificar_registro_disponible, registro_mediciones
    )

    print("\nEl programa continuó su ejecución sin interrupciones.")
