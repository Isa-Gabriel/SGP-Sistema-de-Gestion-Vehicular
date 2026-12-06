# SGP — Sistema de Gestión Vehicular

Aplicación de línea de comandos (CLI) desarrollada en Python para automatizar el registro de entradas, salidas, cálculo de tarifas por minuto y auditoría financiera de un estacionamiento en tiempo real.

## 1. Descripción del Problema

En muchos estacionamientos privados y plazas comerciales, el control de vehículos se realiza mediante boletos físicos anotados manualmente. Este método presenta tres fallos operativos recurrentes:

* **Errores en el cálculo de tarifas:** La conversión manual entre horas de entrada y salida genera cobros inexactos.

* **Pérdida de comprobantes:** El extravío de tickets físicos retrasa el flujo de salida y dificulta el control de ingresos.

* **Falta de visibilidad operativa:** No existe un registro inmediato para consultar cuántos vehículos ocupan el recinto, el dinero recaudado en el turno o los tiempos extremos de estadía.

**SGP** resuelve este problema identificando cada vehículo directamente por su número de placa, midiendo su permanencia con el reloj interno del sistema y manteniendo métricas financieras actualizadas en memoria.

## 2. Instrucciones de Ejecución

### Requisitos previos

* Tener instalado **Python 3.10 o superior** (necesario para la estructura de control **match-case**).

* Sistema operativo Windows (utilizado para la limpieza de pantalla mediante el comando **cls**).

### Pasos para ejecutar

1. Clona o descarga este repositorio en tu equipo local.

2. Abre una terminal (CMD o PowerShell) dentro de la carpeta del proyecto.

3. Ejecuta el archivo principal con el siguiente comando:

```
python parkin _3 estructuras.py

```

## 3. Estructuras de Datos Utilizadas y Justificación Técnica

Para garantizar rapidez de consulta, almacenamiento dinámico y seguridad en los registros financieros, el sistema implementa **tres estructuras de datos fundamentales** de Python:

### 1. Diccionario (**dict**) — **autos_estacionados**

* **Uso en el sistema:** Almacena los vehículos que se encuentran actualmente dentro del estacionamiento usando la placa como clave única y una lista con sus atributos (**\[hora_entrada, modelo_vehiculo, color_vehiculo\]**) como valor.

* **¿Por qué esta estructura y no otra?** A diferencia de una lista donde buscar una placa requeriría recorrer elemento por elemento en tiempo lineal ($O(n)$), el diccionario utiliza tablas hash internas que permiten verificar duplicados, consultar datos y eliminar vehículos al salir en tiempo constante promedio ($O(1)$).

### 2. Lista (**list**) — **historial_ventas**

* **Uso en el sistema:** Funciona como un registro acumulativo e histórico donde se van agregando todos los cobros realizados a lo largo de la jornada.

* **¿Por qué esta estructura y no otra?** No se utilizó un diccionario porque un mismo vehículo (misma placa) puede ingresar y salir múltiples veces en un mismo día; un diccionario sobrescribiría la visita anterior al compartir la misma clave. La lista permite conservar un historial ordenado, cronológico y de tamaño dinámico mediante el método **append()**.

### 3. Tupla (**tuple**) — **registro_venta**

* **Uso en el sistema:** Cada transacción cerrada al momento de cobrar en la salida se empaqueta como una tupla con el formato **(placa_vehiculo, minutos_totales, total_pagar)** antes de guardarse en **historial_ventas**.

* **¿Por qué esta estructura y no una lista?** Por **inmutabilidad e integridad de datos**. Una vez que un vehículo paga y abandona el recinto, su recibo es un registro financiero cerrado que no debe ser modificado ni alterado accidentalmente durante el resto de la ejecución. Además, al tener un tamaño fijo de tres elementos, consume menos memoria que una lista mutable.

## 4. Casos Borde Probados

El sistema incluye validaciones para evitar fallos en tiempo de ejecución ante entradas inesperadas:

* **Consulta sobre estructuras vacías:** Si se intenta listar vehículos o generar reportes financieros cuando **autos_estacionados** o **historial_ventas** están vacíos, el sistema muestra un mensaje informativo sin arrojar errores de índice.

* **Vehículo duplicado en entrada:** Si se digita una placa que ya se encuentra activa dentro del recinto, el sistema bloquea el doble registro.

* **Placa inexistente en salida:** Si el operador intenta cobrar una placa que no está registrada, el programa controla la búsqueda y notifica al usuario sin detenerse.

* **Opciones de menú inválidas:** Tanto el menú principal como el submenú administrativo cuentan con un caso por defecto (**case \_:**) que captura cualquier tecla o número fuera de rango.

## 5. Integrantes del Equipo

* Isaac Gabriel Cubilla Arauz

## 6. Declaración de Uso de Inteligencia Artificial

Para el desarrollo de este proyecto se utilizó **Gemini 3.1 Pro** como herramienta de apoyo técnico para la estructuración modular del menú, optimización en el manejo cronológico con la librería **datetime**, selección de estructuras de datos inmutables y redacción de la documentación técnica. Todo el código resultante fue revisado, probado y validado para asegurarme que el proyecto contara con todo lo pedido.