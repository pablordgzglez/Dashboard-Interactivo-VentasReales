# Dashboard Interactivo de Ventas con Dash

Este proyecto implementa un dashboard interactivo desarrollado con **Dash (Python + Plotly)** para realizar diferentes análisis de datos reales de ventas procedentes de dos archivos CSV.  


---

## Archivos del Proyecto

```
dashboard_ventas.py                              # Script principal del dashboard
parte_1.csv                                      # Primera parte del dataset
parte_2.csv                                      # Segunda parte del dataset
requirements.txt                                 # Dependencias necesarias
```

Todos los archivos deben estar en la **misma carpeta** para que la aplicación funcione correctamente.

---

## Cómo Ejecutar el Dashboard

### 1. Instalar dependencias

```
pip install -r requirements.txt
```

### 2. Ejecutar la aplicación

```
python dashboard_ventas.py
```

### 3. Visualización de resultados

Al ejecutar el script, la consola mostrará una URL similar a:

```
http://127.0.0.1:8050/
```

Copie esa dirección en su navegador y el dashboard se abrirá automáticamente.

---

## Funcionamiento General del Código

El código carga y concatena los datasets `parte_1.csv` y `parte_2.csv`, los cuales en su versión completa ocupan más de 100MB cada uno, por lo que GitHub no permite subirlos y los he modificado reduciendo su tamaño:

```python
df_1 = pd.read_csv('parte_1.csv')
df_2 = pd.read_csv('parte_2.csv')
df = pd.concat([df_1, df_2])
```

A partir de este dataframe unificado, genera múltiples visualizaciones interactivas organizadas en pestañas, cada una asociada a un nivel del trabajo.

---

## Pestañas del Dashboard y qué analiza cada una

### 1. Pestaña: **KPIs y Resumen**

Objetivo: proporcionar una visión global de la empresa.

Incluye:
- Número total de tiendas (`store_nbr`)
- Número total de familias de productos (`family`)
- Número total de estados (`state`)
- **Top 10 productos más vendidos** (gráfico de barras)
- **Ventas mensuales** por año (gráfico de líneas)

Esta pestaña permite identificar:
- Qué familias venden más
- Cómo evolucionan las ventas mes a mes
- Picos y caídas de rendimiento a lo largo del tiempo  
- Estacionalidad general por años

---

### 2. Pestaña: **Interactividad Simple**

Permite analizar una tienda específica usando un **dropdown**.

Incluye:
- **Ventas por año** para la tienda seleccionada (gráfico de barras)
- **Tabla de productos en promoción** en dicha tienda

Análisis posible:
- Comparación del rendimiento de cada tienda a lo largo de los años
- Impacto de promociones en productos concretos
- Comportamiento de cada tienda respecto al promedio

---

### 3. Pestaña: **Análisis Avanzado**

Compuesta por tres secciones:

#### a) Estacionalidad
Analiza ventas diarias, promociones y días festivos para un estado y año concreto.

Incluye:
- Filtro de año
- Filtro de estado
- Selección de variables (ventas, promociones, festivos)
- Gráfico combinado con múltiples líneas

Permite determinar:
- Cómo afectan los días festivos a las ventas
- Relación entre promociones y picos de venta
- Patrones temporales a corto plazo

---

#### b) Comparativa Multidimensional

Gráfico de burbujas interactivo con animación por año.

Variables:
- X: ventas promedio por tienda
- Y: porcentaje de productos en promoción
- Tamaño: transacciones totales
- Color: tipo de tienda (`store_type`)
- Filtro: estado

Permite comparar:
- El rendimiento relativo entre tiendas
- El tipo de tienda que mejor funciona
- Cómo evolucionan los valores año a año

---

#### c) Heatmap de Patrones de Venta

Analiza ventas por:
- Día de la semana
- Semana del año

Incluye:
- Filtro por familia de producto
- Comparación de año actual vs año anterior
- Normalización (absoluta o relativa)

Sirve para:
- Identificar días fuertes y débiles
- Analizar rendimiento semanal a lo largo del año
- Comparar patrones estacionales entre familias

---

### 4. Pestaña: **Ventas por Año y Estado**

Incluye:
- Filtro por año
- Filtro por familia de producto (o todas)
- Gráfico de barras comparando ventas totales por estado

Permite:
- Identificar los estados más rentables
- Comparar regiones entre sí
- Analizar ventas de una familia concreta por ubicación

---

### 5. Pestaña: **Documentación**

Incluye la memoria explicativa con:
- Diseño del dashboard
- Justificación de visualizaciones
- Conclusiones
- Qué aporta cada pestaña
- Cómo interpretar los gráficos

Esta pestaña integra la memoria dentro del propio dashboard, cumpliendo el requisito del trabajo.

---

## Descripción de los Datos

El dataset contiene información de ventas diarias con columnas como:

- `date`  
- `store_nbr`  
- `family`  
- `state`  
- `store_type`  
- `sales`  
- `onpromotion`  
- `holiday_type`  
- `transactions`  
- Derivadas: `year`, `month`, `week`, `quarter`, `day_of_week`

Estas variables permiten analizar el negocio desde múltiples perspectivas:
- Temporal (día, semana, mes, año)
- Geográfica (estado)
- Por producto (familia)
- Por tienda (store_nbr)
- Promociones y festivos
- Transacciones

---

## Tecnologías Utilizadas

- **Python**
- **Dash**
- **Plotly**
- **Pandas**

---

## Autor

**Pablo Rodríguez González**  
Grado en Ingeniería Matemática e Inteligencia Artificial – ICAI  
Trabajo Final: Visualización de Datos
