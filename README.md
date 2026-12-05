# 💧 Práctica: Paradigma Orientado a Objetos (`Practica_MonitorAgua`)

**Institución:** Instituto Politécnico Nacional (IPN) — Escuela Superior de Cómputo (ESCOM)  
**Unidad de Aprendizaje:** Paradigmas de Programación  

---

## 👥 Integrantes

* **Juárez Bobadilla Miguel Isaí**
* **Rojano Soberanes Dayron**

---

## 📝 Descripción General

Aplicación desarrollada en **Python** bajo el **Paradigma de Programación Orientada a Objetos (POO)** que permite registrar cuerpos de agua (lagos, lagunas y jagüeyes) y almacenar mediciones ambientales periódicas de **pH**, **temperatura (°C)**, **oxígeno disuelto (mg/L)** y **turbidez (NTU)** mediante consola. 

El sistema valida los parámetros contra rangos de referencia didácticos, evalúa las condiciones físicas y químicas del agua y gestiona errores operativos mediante excepciones personalizadas, empleando únicamente la biblioteca estándar de Python.

---

## ⚙️ Instrucciones para Activar el Entorno Virtual

Abre una terminal dentro de la carpeta raíz `Practica_MonitorAgua/` y ejecuta el comando correspondiente a tu sistema operativo:

* **Windows (CMD / PowerShell):**
  ```bash
  python -m venv venv
  venv\Scripts\activate
  ```

* **Linux o macOS:**
  ```bash
  python3 -m venv venv
  source venv/bin/activate
  ```

Verifica la versión de Python dentro del entorno activo:
```bash
python --version
```

---

## 🚀 Instrucciones para Ejecutar el Programa

Con el entorno virtual activado, inicia el sistema ejecutando el archivo principal:

```bash
python main.py
```

---

## 📦 Descripción de los Módulos

La solución opera bajo una arquitectura modular separando responsabilidades en archivos `.py` independientes:

1. **`main.py` (Programa Principal):** Despliega el menú interactivo en consola con las 7 opciones del sistema e integra todos los módulos.
2. **`cuerpo_agua.py` (Modelado de Cuerpos de Agua):** Contiene la definición de la clase base `CuerpoAgua` y la subclase `Laguna`.
3. **`medicion.py` (Registro y Validación Ambiental):** Define la clase `MedicionAgua`, encargada de encapsular los atributos de cada medición y validar los rangos permitidos.
4. **`evaluadores.py` (Motor de Diagnóstico):** Implementa las clases `EvaluadorFisico`, `EvaluadorQuimico` y `SistemaEvaluacion` para analizar las condiciones físicas y químicas del agua.
5. **`excepciones.py` (Excepciones Personalizadas):** Define la jerarquía de errores propios `ErrorMedicion`, `ValorFueraDeRango` y `ErrorRegistro` heredados de `Exception`.
6. **`manejador_errores.py` (Gestión de Errores):** Contiene las funciones que capturan, identifican y muestran mensajes descriptivos ante errores en tiempo de ejecución sin interrumpir el programa.

---

## 🧬 Implementación de Herencia Simple, Herencia Múltiple y MRO

* **Herencia Simple:** Se implementó en `cuerpo_agua.py` mediante la relación `Laguna(CuerpoAgua)`. La subclase reutiliza el constructor de la clase padre invocando `super().__init__()`, hereda los atributos `nombre` (público) y `_ubicacion` (protegido), incorpora `profundidad` y `numero_puntos_muestreo`, y sobrescribe el método `evaluar_estado()` para brindar un diagnóstico específico.
* **Herencia Múltiple:** Se implementó en `evaluadores.py` mediante `SistemaEvaluacion(EvaluadorFisico, EvaluadorQuimico)`, combinando los métodos de evaluación física (`evaluar_temperatura()`, `evaluar_turbidez()`) y química (`evaluar_ph()`, `evaluar_oxigeno()`) dentro de `evaluar_calidad()`.
* **MRO (Method Resolution Order):** Ambas clases padre (`EvaluadorFisico` y `EvaluadorQuimico`) definen un método con el mismo nombre para probar la resolución de conflictos. Al consultar `SistemaEvaluacion.mro()`, Python devuelve `[SistemaEvaluacion, EvaluadorFisico, EvaluadorQuimico, object]`, demostrando que busca primero en la clase hija y después recorre las clases padre de izquierda a derecha según el orden en que fueron declaradas.

---

## 🛠️ Desarrollo por Etapas de la Práctica

1. **Actividad 1 (Preparación del entorno):** Creación del directorio `Practica_MonitorAgua` y configuración del entorno virtual `venv` con la biblioteca estándar de Python.
2. **Actividad 2 (Organización de módulos):** Separación de responsabilidades en 6 archivos `.py` independientes importados desde `main.py`.
3. **Actividad 3 (Clases, atributos y métodos):** Implementación de `MedicionAgua` con encapsulamiento (`fecha` y `turbidez` públicos, `_temperatura` protegido, `__ph` y `__oxigeno` privados con *getters* y *setters*) y validación de rangos (`pH` 6.5–8.5, `temperatura` 0–35 °C, `oxígeno` >= 5 mg/L, `turbidez` 0–10 NTU).
4. **Actividad 4 (Herencia simple y sobrescritura):** Implementación de `CuerpoAgua` y `Laguna`, uso de `super()` y sobrescritura de `evaluar_estado()`.
5. **Actividad 5 (Herencia múltiple y MRO):** Implementación de `EvaluadorFisico`, `EvaluadorQuimico` y `SistemaEvaluacion`, uso de `super()` y consulta de `SistemaEvaluacion.mro()`.
6. **Actividad 6 (Excepciones personalizadas):** Creación de `ErrorMedicion`, `ValorFueraDeRango` y `ErrorRegistro` heredadas de `Exception`, gestionadas con `try`, `except` y `raise` en `manejador_errores.py`.
7. **Actividad 7 (Integración):** Integración de todos los módulos en el menú de consola de `main.py`.

---

## 📸 Evidencias de las Pruebas Obligatorias

A continuación se presentan las capturas de ejecución correspondientes a cada una de las pruebas solicitadas en la práctica:

### Prueba 1. Registro correcto
Registro del cuerpo de agua **Laguna Azul** (*Estado de México*, tipo *Laguna*, profundidad de *8 metros*, *3 puntos de muestreo*) y captura de una medición válida (`Fecha: 20/11/2026`, `pH: 7.2`, `Temperatura: 22 °C`, `Oxígeno disuelto: 7 mg/L`, `Turbidez: 4 NTU`).

![Prueba 1 - Registro correcto](imagenes/Prueba1.png)

---

### Prueba 2. Valores fuera de rango
Intento de registro de una medición con valores inválidos (`pH: 15`, `Temperatura: -5 °C`, `Oxígeno disuelto: 3 mg/L`, `Turbidez: -2 NTU`), comprobando que el sistema detecta los errores y muestra los mensajes personalizados correspondientes.

![Prueba 2 - Valores fuera de rango](imagenes/Prueba2.png)

---

### Prueba 3. Modificación de atributos
Modificación controlada de los atributos privados `pH` y `oxígeno disuelto` de una medición previamente registrada utilizando los métodos definidos en `MedicionAgua`, seguida de la consulta de los nuevos valores.

![Prueba 3 - Modificación de atributos](imagenes/Prueba3.png)

---

### Prueba 4. Herencia y sobrescritura
Creación de una instancia de `Laguna` comprobando que puede utilizar los métodos heredados de `CuerpoAgua` así como su método sobrescrito `evaluar_estado()`.

![Prueba 4 - Herencia y sobrescritura](imagenes/Prueba4.png)

![Prueba 4.1 - Continuación de herencia y sobrescritura](imagenes/prueba4_1.png)

---

### Prueba 5. Herencia múltiple y MRO
Ejecución del método `SistemaEvaluacion.mro()` y demostración de qué método se ejecuta primero cuando existe un nombre repetido en ambas clases padre (`EvaluadorFisico` y `EvaluadorQuimico`).

![Prueba 5 - Herencia múltiple y MRO](imagenes/Prueba5.png)

---

### Prueba 6. Manejo de errores
Intento de consulta de una medición inexistente comprobando que el sistema muestra un mensaje controlado sin finalizar inesperadamente.

![Prueba 6 - Manejo de errores](imagenes/Prueba6.png)
