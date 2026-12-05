from cuerpo_agua import CuerpoAgua, Laguna
from evaluadores import SistemaEvaluacion
from excepciones import ErrorRegistro
from manejador_errores import (
    ejecutar_operacion_segura,
    validar_parametros_medicion,
    verificar_registro_disponible,
)
from medicion import MedicionAgua


def registrar_cuerpo_agua():
    print("\n--- REGISTRO DE CUERPO DE AGUA ---")
    nombre = input("Nombre del cuerpo de agua: ").strip()
    ubicacion = input("Ubicación: ").strip()
    es_laguna = input("¿Es una laguna? (s/n): ").strip().lower()

    if es_laguna == "s":
        profundidad = float(input("Profundidad (m): "))
        puntos = int(input("Número de puntos de muestreo: "))
        cuerpo = Laguna(nombre, ubicacion, profundidad, puntos)
    else:
        tipo = input("Tipo de cuerpo de agua (ej. Río, Presa): ").strip()
        cuerpo = CuerpoAgua(nombre, ubicacion, tipo)

    print("Cuerpo de agua registrado correctamente.")
    return cuerpo


def registrar_medicion(mediciones: list) -> None:
    print("\n--- REGISTRO DE MEDICIÓN ---")
    fecha = input("Fecha de la medición (ej. 04/12/2026): ").strip()
    temperatura = float(input("Temperatura (°C): "))
    ph = float(input("pH: "))
    oxigeno = float(input("Oxígeno disuelto (mg/L): "))
    turbidez = float(input("Turbidez (NTU): "))

    validar_parametros_medicion(temperatura, ph, oxigeno, turbidez)

    nueva_medicion = MedicionAgua(fecha, temperatura, ph, oxigeno, turbidez)
    mediciones.append(nueva_medicion)
    print("Medición registrada exitosamente.")


def consultar_cuerpo_agua(cuerpo) -> None:
    print("\n--- INFORMACIÓN DEL CUERPO DE AGUA ---")
    if cuerpo is None:
        raise ErrorRegistro(
            "Todavía no se ha registrado ningún cuerpo de agua."
        )

    if isinstance(cuerpo, Laguna):
        cuerpo.mostrar_informacion_laguna()
    else:
        cuerpo.mostrar_informacion()


def consultar_mediciones(mediciones: list) -> None:
    print("\n--- MEDICIONES REGISTRADAS ---")
    verificar_registro_disponible(mediciones)

    for indice, medicion in enumerate(mediciones, start=1):
        print(f"\n[Medición #{indice}]")
        medicion.mostrar_informacion()


def modificar_medicion(mediciones: list) -> None:
    print("\n--- MODIFICACIÓN DE pH Y OXÍGENO DISUELTO ---")
    verificar_registro_disponible(mediciones)

    consultar_mediciones(mediciones)
    indice = int(input("\nNúmero de medición a modificar (ej. 1): ")) - 1

    if indice < 0 or indice >= len(mediciones):
        raise ErrorRegistro("El número de medición seleccionado no existe.")

    medicion = mediciones[indice]
    nuevo_ph = float(input("Nuevo valor de pH: "))
    nuevo_oxigeno = float(input("Nuevo valor de oxígeno disuelto (mg/L): "))

    # Valida que los nuevos valores estén dentro de rango
    validar_parametros_medicion(
        medicion._temperatura, nuevo_ph, nuevo_oxigeno, medicion.turbidez
    )

    # Uso explícito de los métodos setters de MedicionAgua
    medicion.set_ph(nuevo_ph)
    medicion.set_oxigeno(nuevo_oxigeno)

    print("\nValores actualizados correctamente:")
    print(f" -> Nuevo pH (usando get_ph): {medicion.get_ph()}")
    print(
        " -> Nuevo oxígeno disuelto (usando get_oxigeno):"
        f" {medicion.get_oxigeno()} mg/L"
    )


def evaluar_calidad_agua(
    cuerpo, mediciones: list, evaluador: SistemaEvaluacion
) -> None:
    print("\n--- EVALUACIÓN DE CALIDAD DEL AGUA ---")
    if cuerpo is None:
        raise ErrorRegistro(
            "Debe registrar un cuerpo de agua antes de realizar la evaluación."
        )

    verificar_registro_disponible(mediciones)
    cuerpo.evaluar_estado()

    ultima = mediciones[-1]
    calidad_ok = evaluador.evaluar_calidad(
        temperatura=ultima._temperatura,
        turbidez=ultima.turbidez,
        ph=ultima.get_ph(),
        oxigeno=ultima.get_oxigeno(),
    )

    print(
        "Resultado de parámetros físico-químicos (última medición del"
        f" {ultima.fecha}):"
    )
    if calidad_ok:
        print(
            "-> Calidad ÓPTIMA: Cumple con todos los criterios del sistema de"
            " evaluación."
        )
    else:
        print(
            "-> Calidad DEFICIENTE: Uno o más parámetros exceden el criterio"
            " estricto."
        )

    print(evaluador.obtener_reporte_sistema())


def mostrar_mro() -> None:
    print("\n--- ORDEN DE RESOLUCIÓN DE MÉTODOS (MRO) ---")
    for clase in SistemaEvaluacion.mro():
        print(f" -> {clase.__name__}")


def main() -> None:
    cuerpo_actual = None
    mediciones = []
    sistema_evaluacion = SistemaEvaluacion()

    while True:
        print("\nSISTEMA DE MONITOREO DE CALIDAD DEL AGUA")
        print("1. Registrar un cuerpo de agua.")
        print("2. Registrar una medición.")
        print("3. Consultar información del cuerpo de agua.")
        print("4. Consultar todas las mediciones registradas.")
        print("5. Evaluar la calidad del agua.")
        print("6. Mostrar el orden MRO del sistema de evaluación.")
        print("7. Salir.")
        print("8. Modificar pH y oxígeno disuelto de una medición.")

        opcion = input("\nSeleccione una opción: ").strip()

        if opcion == "1":
            resultado = ejecutar_operacion_segura(registrar_cuerpo_agua)
            if resultado is not None:
                cuerpo_actual = resultado

        elif opcion == "2":
            ejecutar_operacion_segura(registrar_medicion, mediciones)

        elif opcion == "3":
            ejecutar_operacion_segura(consultar_cuerpo_agua, cuerpo_actual)

        elif opcion == "4":
            ejecutar_operacion_segura(consultar_mediciones, mediciones)

        elif opcion == "5":
            ejecutar_operacion_segura(
                evaluar_calidad_agua,
                cuerpo_actual,
                mediciones,
                sistema_evaluacion,
            )

        elif opcion == "6":
            mostrar_mro()

        elif opcion == "7":
            print("Saliendo del sistema de monitoreo...")
            break

        elif opcion == "8":
            ejecutar_operacion_segura(modificar_medicion, mediciones)

        else:
            print("Opción no válida. Intente nuevamente con un número del 1 al 8.")


if __name__ == "__main__":
    main()
