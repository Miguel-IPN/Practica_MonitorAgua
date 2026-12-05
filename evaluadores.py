class EvaluadorFisico:

    def evaluar_temperatura(self, temperatura: float) -> bool:
        return 0 <= temperatura <= 35

    def evaluar_turbidez(self, turbidez: float) -> bool:
        return 0 <= turbidez <= 10

    # Método con el mismo nombre en ambas clases padre para demostrar el MRO
    def generar_reporte(self) -> str:
        return "Reporte generado desde EvaluadorFisico (parámetros físicos)."


class EvaluadorQuimico:

    def evaluar_ph(self, ph: float) -> bool:
        return 6.5 <= ph <= 8.5

    def evaluar_oxigeno(self, oxigeno: float) -> bool:
        return oxigeno >= 5

    # Método homónimo para demostrar el MRO
    def generar_reporte(self) -> str:
        return "Reporte generado desde EvaluadorQuimico (parámetros químicos)."


class SistemaEvaluacion(EvaluadorFisico, EvaluadorQuimico):

    # Sobrescritura de un método existente de una clase padre (EvaluadorFisico)
    def evaluar_turbidez(self, turbidez: float) -> bool:
        # Se usa super() para reutilizar la validación base y agregar una regla más estricta
        valido_base = super().evaluar_turbidez(turbidez)
        return valido_base and turbidez <= 5

    # Método que invoca los métodos de ambas clases padre
    def evaluar_calidad(
        self, temperatura: float, turbidez: float, ph: float, oxigeno: float
    ) -> bool:
        temp_ok = self.evaluar_temperatura(temperatura)
        turb_ok = self.evaluar_turbidez(turbidez)
        ph_ok = self.evaluar_ph(ph)
        oxi_ok = self.evaluar_oxigeno(oxigeno)

        return temp_ok and turb_ok and ph_ok and oxi_ok

    # Método que usa super() para demostrar cómo Python resuelve el método homónimo
    def obtener_reporte_sistema(self) -> str:
        return super().generar_reporte()


if __name__ == "__main__":
    sistema = SistemaEvaluacion()

    # 1. Consultar e imprimir el MRO
    print("Orden de Resolución de Métodos (MRO):")
    print(SistemaEvaluacion.mro())

    # 2. Comprobar cuál método homónimo se ejecuta primero
    print("\nPrueba de MRO con método homónimo:")
    print(sistema.obtener_reporte_sistema())

    # 3. Prueba de evaluación integral
    resultado = sistema.evaluar_calidad(
        temperatura=22.0, turbidez=4.0, ph=7.2, oxigeno=6.5
    )
    print(
        "\n¿Cumple con la calidad integral?:"
        f" {'Sí' if resultado else 'No'}"
    )
