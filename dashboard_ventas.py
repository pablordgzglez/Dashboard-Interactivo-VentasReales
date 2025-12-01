import pandas as pd
from plotly import express as px
from dash import Dash, html, dcc, Input, Output, dash_table
import plotly.graph_objects as go

#Cargar los datos desde los archivos CSV según estaba establecido en el enunciado
df_1 = pd.read_csv('parte_1.csv', sep=",")
df_2 = pd.read_csv('parte_2.csv', sep=",")
df = pd.concat([df_1, df_2])


#Número total de tiendas, productos y estados
num_tiendas = df['store_nbr'].nunique()
num_productos = df['family'].nunique()
num_estados = df['state'].nunique()


#Agrupar las ventas por producto y calcular el total
ventas_por_producto = df.groupby('family')['sales'].sum().nlargest(10).reset_index()

#Crear el gráfico de barras
grafico_barras = px.bar(
    ventas_por_producto,
    x='family',
    y='sales',
    title='Top 10 Productos Más Vendidos',
    labels={'family': 'Producto', 'sales': 'Ventas Totales'},
    text='sales'
)

#Agrupar las ventas por mes y calcular el total
ventas_mensuales = df.groupby(['year', 'month'])['sales'].sum().reset_index()

#Crear el gráfico de líneas
grafico_lineas = px.line(
    ventas_mensuales,
    x='month',
    y='sales',
    color='year',
    title='Ventas Mensuales',
    labels={'month': 'Mes', 'sales': 'Ventas Totales', 'year': 'Año'}
)

#Inicializar la app Dash
app = Dash(__name__)

#Layout de la aplicación
app.layout = html.Div([
    #Encabezado principal
    html.H1('Dashboard de KPIs de Ventas', style={'textAlign': 'center'}),
    
    #Pestañas
    dcc.Tabs([
        #Pestaña Nivel 1: KPIs y Resumen
        dcc.Tab(label='KPIs y Resumen', children=[
            html.Div([
                html.Div([
                    html.Div([
                        html.H3('Número Total de Tiendas'),
                        html.P(f"{num_tiendas}")
                    ], style={'width': '30%', 'height': '20vh', 'display': 'inline-block', 'textAlign': 'center'}),
                    html.Div([
                        html.H3('Número Total de Productos'),
                        html.P(f"{num_productos}")
                    ], style={'width': '30%', 'height': '20vh', 'display': 'inline-block', 'textAlign': 'center'}),
                    html.Div([
                        html.H3('Número Total de Estados'),
                        html.P(f"{num_estados}")
                    ], style={'width': '30%', 'height': '20vh', 'display': 'inline-block', 'textAlign': 'center'})
                ]),
                #Gráfico de barras: Top 10 productos más vendidos
                html.Div([
                    dcc.Graph(id='grafico-barras', figure=grafico_barras)
                ], style={'width': '90%', 'height': '60vh', 'display': 'inline-block'}),
                #Gráfico de líneas: Ventas mensuales
                html.Div([
                    dcc.Graph(id='grafico-lineas', figure=grafico_lineas)
                ], style={'width': '90%', 'height': '60vh', 'display': 'inline-block'})
            ])
        ]),

        #Pestaña Nivel 2: Interactividad Simple
        dcc.Tab(label='Interactividad Simple', children=[
            html.Div([
                html.H3('Selecciona una tienda:'),
                dcc.Dropdown(
                    id='dropdown-tiendas',
                    options=[{'label': f'Tienda {i}', 'value': i} for i in df['store_nbr'].unique()],
                    value=df['store_nbr'].unique()[0]
                )
            ], style={'width': '50%', 'height': '10vh', 'marginBottom': '20px'}),
            #Gráfico: Ventas anuales por tienda
            html.Div([
                html.H3('Ventas por Año:'),
                dcc.Graph(id='grafico-ventas-anuales')
            ], style={'width': '80%', 'height': '60vh', 'display': 'inline-block'}),
            #Tabla: Resumen de productos en promoción
            html.Div([
                html.H3('Resumen de Productos en Promoción:'),
                dash_table.DataTable(
                    id='tabla-promociones',
                    columns=[
                        {'name': 'Familia', 'id': 'family'},
                        {'name': 'Productos en Promoción', 'id': 'onpromotion'}
                    ],
                    style_table={'overflowX': 'auto'},
                    style_cell={'textAlign': 'center'},
                    style_header={'backgroundColor': 'lightgrey', 'fontWeight': 'bold'}
                )
            ], style={'width': '80%', 'height': '30vh', 'marginTop': '20px'})
        ]),

        #Pestaña Nivel 3: Análisis Avanzado
        dcc.Tab(label='Análisis Avanzado', children=[
            html.Div([
                html.H3('Filtros de Estacionalidad:', style={'marginTop': '20px'}),
                html.Div([
                    dcc.Dropdown(
                        id='dropdown-estacionalidad-ano',
                        options=[{'label': f'Año {ano}', 'value': ano} for ano in df['year'].unique()],
                        value=df['year'].min(),
                        style={'width': '45%', 'marginRight': '5px'}
                    ),
                    dcc.Dropdown(
                        id='dropdown-estacionalidad-estado',
                        options=[{'label': estado, 'value': estado} for estado in df['state'].unique()],
                        value=df['state'].unique()[0],
                        style={'width': '45%'}
                    )
                ], style={'display': 'flex', 'justifyContent': 'center', 'marginBottom': '20px'}),
                dcc.Checklist(
                    id='checklist-estacionalidad',
                    options=[
                        {'label': 'Ventas Diarias', 'value': 'sales'},
                        {'label': 'Productos en Promoción', 'value': 'onpromotion'},
                        {'label': 'Días Festivos', 'value': 'holiday'}
                    ],
                    value=['sales', 'onpromotion'],
                    inline=True
                ),
                dcc.Graph(id='grafico-estacionalidad', style={'width': '90%', 'height': '70vh', 'display': 'inline-block'})
            ]),
            #Análisis comparativo
            html.Div([
                html.H3('Análisis Comparativo Multidimensional:', style={'marginTop': '40px'}),
                dcc.Dropdown(
                    id='dropdown-comparativo-estado',
                    options=[{'label': estado, 'value': estado} for estado in df['state'].unique()],
                    value=df['state'].unique()[0],
                    placeholder='Selecciona un estado',
                    style={'width': '50%', 'marginBottom': '20px'}
                ),
                dcc.Graph(id='grafico-burbujas', style={'width': '90%', 'height': '70vh', 'display': 'inline-block'})
            ]),
            #Heatmap
            html.Div([
                html.H3('Análisis de Patrones de Venta: Heatmap', style={'marginTop': '40px'}),
                html.Div([
                    dcc.Dropdown(
                        id='dropdown-familia-heatmap',
                        options=[{'label': 'Todas las Familias', 'value': 'all'}] + 
                                [{'label': familia, 'value': familia} for familia in df['family'].unique()],
                        value='all',
                        placeholder='Selecciona una familia de producto',
                        style={'width': '45%', 'marginRight': '5%'}
                    ),
                    dcc.Dropdown(
                        id='dropdown-periodo-heatmap',
                        options=[
                            {'label': 'Año Actual', 'value': 'Año Actual'},
                            {'label': 'Año Actual vs Anterior', 'value': 'Año Actual vs Anterior'}
                        ],
                        value='Año Actual',
                        placeholder='Selecciona un período',
                        style={'width': '45%'}
                    ),
                ], style={'display': 'flex', 'justifyContent': 'center', 'marginBottom': '20px'}),
                html.Div([
                    dcc.RadioItems(
                        id='radio-normalizacion-heatmap',
                        options=[
                            {'label': 'Valores Absolutos', 'value': 'abs'},
                            {'label': 'Valores Relativos', 'value': 'rel'}
                        ],
                        value='abs',
                        inline=True,
                        style={'textAlign': 'center', 'marginBottom': '20px'}
                    )
                ]),
                dcc.Graph(
                    id='heatmap-ventas',
                    style={'width': '90%', 'height': '70vh', 'margin': 'auto'}
                )
            ])

        ]),

        #Nueva pestaña de ventas por año y estado
        dcc.Tab(label='Ventas por Año y Estado', children=[
            html.Div([
                html.H3('Selecciona un Año:', style={'marginTop': '20px'}),
                dcc.Dropdown(
                    id='dropdown-ano-ventas',
                    options=[{'label': str(ano), 'value': ano} for ano in sorted(df['year'].unique())],
                    value=sorted(df['year'].unique())[0],
                    placeholder='Selecciona un año',
                    style={'width': '45%', 'height': '10vh', 'marginRight': '5%'}
                ),
                html.H3('Selecciona una Familia de Producto:', style={'marginTop': '20px'}),
                dcc.Dropdown(
                    id='dropdown-familia-ventas',
                    options=[{'label': 'Ventas Totales', 'value': 'all'}] + 
                            [{'label': familia, 'value': familia} for familia in df['family'].unique()],
                    value='all',
                    placeholder='Selecciona una familia de producto',
                    style={'width': '45%', 'height': '10vh'}
                ),
                dcc.Graph(id='grafico-ventas-ano-estado')
            ], style={'width': '90%', 'height': '70vh', 'display': 'inline-block'})
        ]),

        #Pestaña Documentación en la que dedico un párrafo a cada pestaña
        dcc.Tab(label='Documentación', children=[
            html.Div([
                html.H3('Decisiones de Diseño y Análisis', style={'textAlign': 'center', 'marginTop': '20px'}),
                html.Div([
                    html.H4('Introducción al Dashboard'),
                    html.P("""
                    El dashboard está diseñado para facilitar la visualización de los KPIs de ventas de la empresa, como analista de ella. A través de él, se pueden analizar
                    datos de ventas por tienda, producto, estado y tiempo de manera sencilla y dinámica.
                    """),
                    
                    html.H4('Pestaña 1: KPIs y Resumen'),
                    html.P("""
                    Esta pestaña proporciona una visión general de los datos de forma clara y concisa:
                    - Contadores numéricos para mostrar:
                    + Número total de tiendas: Nos muestra el tamaño de la empresa.
                    + Número total de productos: Da una idea de la amplitud del catálogo.
                    + Número total de estados: Refleja el alcance geográfico de la compañía.
                    Dichos datos se complementan, a su vez, con un gráfico de barras para mostrar las ventas por categoría de producto, destacando las familias más populares y un gráfico
                    de líneas para mostrar la evolución de las ventas a lo largo del tiempo. Con ellos podemos observar los productos que más gustan al cliente, así como los meses más
                    y menos exitosos y nuestra evolución con los años, de lo cual podemos sacar conclusiones. Entre ellas podríamos destacar la cantidad de productos de cada familia que 
                    debemos sacar a la venta, las promociones que deberíamos hacer en determinados meses con el fin de no bajar los beneficios o incluso (con las ventas de cada año) saber
                    si estamos mejorando nuestro trabajo.
                    Está diseñada para proporcionar una visión rápida de los datos más generales. Por ello, es un diseño sencillo, el cual es muy fácil de comprender y visualizar, con el 
                    objetivo de mostrar la mayor claridad posible.
                    """),

                    html.H4('Pestaña 2: Interactividad Simple'),
                    html.P("""
                    Permite explorar datos de ventas de manera personalizada:
                    - Dropdown Selector: Selecciona una tienda para analizar su rendimiento.
                    - Gráfico de Ventas Anuales: Muestra cómo han cambiado las ventas de la tienda elegida a lo largo de los años.
                    - Tabla de Promociones: Resume las promociones activas para cada categoría de producto en la tienda seleccionada.
                    A través de esta pestaña somos capaces de analizar el rendimiento por año de cada tienda en particular y sus productos en promoción con el fin de tomar medidas en 
                    función de su mejora o caída.    
                    En cuanto a su diseño, para lograr que fuera lo más visual posible, se presenta únicamente un filtro interactivo que permiten explorar los datos específicos de cada
                    tienda. De esta manera, con seleccionar una tienda se muestran sus ventas anuales (dando un dato aproximado, el cual se puede también conocer de manera exacta al sostener
                    el cursor encima de cada año), junto con un resumen de productos en promoción instantáneamente.
                    """),

                    html.H4('Pestaña 3: Análisis Avanzado'),
                    html.P("""
                    El objetivo de esta pestaña es analizar los datos teniendo en cuenta más variables y yendo a los casos más específicos:
                    - Análisis de Estacionalidad:
                    + Filtros para año y estado, además de variables seleccionables (ventas diarias, promociones, días festivos).
                    + Muestra correlaciones entre eventos como promociones y picos de ventas.
                    - Análisis Comparativo Multidimensional:
                    + Gráfico de burbujas donde cada burbuja representa una tienda con dimensiones de ventas promedio, promociones, transacciones y tipo de tienda.
                    - Heatmap donde ver la intensidad de ventas por dia de la semana en cada semana del año.
                    En dicha pestaña podemos analizar de manera más clara la relación entre las promociones y las ventas así como las transacciones para cada tipo de tienda en cada estado y 
                    conocer, para cada uno, sus datos específicos de ventas diarias, promociones o días festivos. También podemos observar el día de la semana donde más ventas se realizaron 
                    de un determinado producto a escoger para cada semana del año y así conocer, por ejemplo, nuestros días más fuertes en comparación al resto en una misma semana. 
                    Esta pestaña muestra un diseño más complicado con el objetivo de lograr un análisis profundo. Con el objetivo de que fuera lo más sencilla posible para solizitar datos,
                    visualizarlos y trabajar con ellos, decidí establecer los filtros de cada gráfico encima de cada uno, pudiendo establecer varios filtros y variables a la vez. A través 
                    de dicha pestaña es muy fácil obtener conclusiones generales muy rápidamente de diversos datos correlacionados, pero también es posible conocer datos más específicos al
                    mantener el cursor encima de aquello que se quiera analizar por lo que la pestaña resulta muy completa y efectiva.
                           
                    """),

                    html.H4('Pestaña 4: Ventas por Año y Estado'),
                    html.P("""
                    Combina filtros por año y familia de producto para mostrar un gráfico de barras que representa las ventas totales por estado según el año y la familia seleccionados o
                    incluso las ventas totales.
                    Al no contar con ninguna pestaña con la que poder comparar las ventas entre los distintos estados, decidí incluir una adicional con la que poder analizar los estados
                    donde más ventas se realizan en total o de distintos productos. 
                    Esta pestaña, dado que está diseñada para comparar las ventas totales o familias específicas por estado, permite aplicar filtros por año y familia de producto encima
                    del gráfico que se desea observar. En él, es muy fácil identificar de forma clara la cantidad de ventas de cada estado en relación con los demás, pero si se desea conocer
                    datos más específicos y cantidades exactas de cada uno, también es posible sosteniendo el cursor por encima. Así, esta pestaña facilita el análisis regional y la 
                    identificación de oportunidades o problemas en ubicaciones específicas.
                    """),

                    html.P("""
                    Cabe resaltar además que todo gráfico del dashboard muestra un título de aquello que se está analizando en cada momento, cambiando en función de los filtros establecidos
                    para dicho análisis.
                    """)
                ], style={'padding': '20px'})
            ])
        ])
    ])
])
#Callbacks para Nivel 2
@app.callback(
    Output('grafico-ventas-anuales', 'figure'),
    Output('tabla-promociones', 'data'),
    Input('dropdown-tiendas', 'value')
)
def actualizar_vistas(tienda_seleccionada):
    datos_tienda = df[df['store_nbr'] == tienda_seleccionada]
    
    #Gráfico de ventas por año
    grafico_ventas = px.bar(
        datos_tienda.groupby('year', as_index=False)['sales'].sum(),
        x='year', y='sales', text='sales',
        title=f'Ventas Anuales para Tienda {tienda_seleccionada}'
    )
    grafico_ventas.update_traces(texttemplate='%{text:.2s}', textposition='outside')
    
    #Tabla de productos en promoción
    resumen_promociones = datos_tienda.groupby('family', as_index=False)['onpromotion'].sum()
    resumen_promociones = resumen_promociones[resumen_promociones['onpromotion'] > 0]
    
    return grafico_ventas, resumen_promociones.to_dict('records')

#Callbacks para Nivel 3
@app.callback(
    Output('grafico-estacionalidad', 'figure'),
    Input('dropdown-estacionalidad-ano', 'value'),
    Input('dropdown-estacionalidad-estado', 'value'),
    Input('checklist-estacionalidad', 'value')
)


def actualizar_estacionalidad(ano, estado, variables):
    datos = df[(df['year'] == ano) & (df['state'] == estado)]
    fig = go.Figure()

    #Añadir ventas diarias si está seleccionada
    if 'sales' in variables:
        fig.add_trace(go.Scatter(
            x=datos['date'],
            y=datos['sales'],
            mode='lines',
            name='Ventas Diarias',
            line=dict(color='blue')  #Línea azul para ventas diarias
        ))

    #Añadir productos en promoción si está seleccionada
    if 'onpromotion' in variables:
        fig.add_trace(go.Scatter(
            x=datos['date'],
            y=datos['onpromotion'],
            mode='lines',
            name='Productos en Promoción',
            line=dict(color='green')  #Línea verde para promociones
        ))

    #Añadir línea para días festivos si está seleccionada
    if 'holiday' in variables:
        festivos = datos[datos['holiday_type'] == 'Holiday']
        fig.add_trace(go.Scatter(
            x=festivos['date'],
            y=festivos['sales'],
            mode='lines',
            name='Ventas en Días Festivos',
            line=dict(color='red')  #Línea roja para días festivos
        ))

    #Configuración del gráfico
    fig.update_layout(
        title=f'Estacionalidad en {estado} para el año {ano}',
        xaxis_title='Fecha',
        yaxis_title='Valores',
        xaxis=dict(showgrid=True),
        yaxis=dict(showgrid=True),
        legend=dict(title='Variables Seleccionadas')
    )

    return fig


@app.callback(
    Output('grafico-burbujas', 'figure'),
    Input('dropdown-comparativo-estado', 'value')
)
#Función para actualizar el gráfico de burbujas basado en el estado seleccionado
def actualizar_burbujas(estado):
    #Calcula el promedio de ventas por grupo, el promedio de productos en promoción por grupo y suma el número total de transacciones por grupo.
    datos = df[df['state'] == estado]
    datos_agg = datos.groupby(['store_nbr', 'store_type', 'year'], as_index=False).agg({
        'sales': 'mean', 'onpromotion': 'mean', 'transactions': 'sum'
    })
    #Asignamos a cada variable su identificador (ej: tamaño burbuja = transacciones)
    fig = px.scatter(
        datos_agg, x='sales', y='onpromotion', size='transactions', color='store_type',
        hover_name='store_nbr', animation_frame='year', labels={
            'sales': 'Ventas Promedio', 'onpromotion': '% Productos en Promoción'
        }, title=f'Comparativo para el Estado: {estado}'
    )
    return fig

@app.callback(
    Output('heatmap-ventas', 'figure'),
    Input('dropdown-familia-heatmap', 'value'),
    Input('dropdown-periodo-heatmap', 'value'),
    Input('radio-normalizacion-heatmap', 'value')
)
def actualizar_heatmap(familia_seleccionada, periodo, normalizacion):
    #Filtrar datos según familia
    datos = df if familia_seleccionada == 'all' else df[df['family'] == familia_seleccionada]

    #Filtrar datos según el período
    if periodo == 'Año Actual':
        datos = datos[datos['year'] == df['year'].max()]
    elif periodo == 'Año Actual vs Anterior':
        anos = [df['year'].max(), df['year'].max() - 1]
        datos = datos[datos['year'].isin(anos)]
    
    #Agrupar datos por día de la semana y semana del año 
    datos_agg = datos.groupby(['day_of_week', 'week'], as_index=False)['sales'].sum()
    x_axis = 'week'
    x_label = 'Semana del Año'
    
    #Orden lógico de días de la semana
    dias_semana = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
    datos_agg['day_of_week'] = pd.Categorical(datos_agg['day_of_week'], categories=dias_semana, ordered=True)
    datos_agg = datos_agg.sort_values('day_of_week')

    #Normalización (relativa)
    if normalizacion == 'rel':
        max_valor = datos_agg['sales'].max()
        datos_agg['sales'] = datos_agg['sales'] / max_valor if max_valor else datos_agg['sales']

    #Crear heatmap
    fig = px.density_heatmap(
        datos_agg,
        x=x_axis,
        y='day_of_week',
        z='sales',
        color_continuous_scale='Viridis',
        labels={
            x_axis: x_label,
            'day_of_week': 'Día de la Semana',
            'sales': 'Ventas' if normalizacion == 'abs' else 'Ventas (Relativas)'
        },
        hover_data={
            x_axis: True,
            'day_of_week': True,
            'sales': True
        }
    )
    fig.update_layout(
        title=f"Patrones de Venta: {familia_seleccionada if familia_seleccionada != 'all' else 'Todas las Familias'}",
        xaxis_title=x_label,
        yaxis_title='Día de la Semana'
    )
    return fig


#Callback para actualizar el gráfico de ventas por año, estado y familia
@app.callback(
    Output('grafico-ventas-ano-estado', 'figure'),
    Input('dropdown-ano-ventas', 'value'),
    Input('dropdown-familia-ventas', 'value')
)
def actualizar_ventas_ano_estado(ano_seleccionado, familia_seleccionada):
    #Filtrar por año y, si corresponde, por familia
    datos_filtrados = df[df['year'] == ano_seleccionado]
    if familia_seleccionada != 'all':
        datos_filtrados = datos_filtrados[datos_filtrados['family'] == familia_seleccionada]
    
    #Agrupar por estado y calcular ventas totales
    ventas_estado = datos_filtrados.groupby('state', as_index=False)['sales'].sum()
    titulo = f"Ventas Totales por Estado en {ano_seleccionado}" if familia_seleccionada == 'all' \
             else f"Ventas por Estado en {ano_seleccionado} para {familia_seleccionada}"
    
    #Crear gráfico
    fig = px.bar(
        ventas_estado,
        x='state',
        y='sales',
        title=titulo,
        labels={'sales': 'Ventas Totales', 'state': 'Estado'}
    )
    fig.update_layout(xaxis_title='Estado', yaxis_title='Ventas Totales')
    return fig



if __name__ == '__main__':
    app.run_server()


