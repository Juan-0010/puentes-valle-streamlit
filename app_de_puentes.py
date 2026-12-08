##TALLER DE SEGUIMIENTO #3 
#Puentes de la red vial departamental del valle del cauca
#Pregunta a responder 
#En qué estado se encuentran los puentes de la red vial departamental del valle del cauca?
 
##Importamos las librerías necesarias

import pandas as pd
import streamlit as st
import plotly.express as px

################################
# CARGA DE LOS DATOS
ruta = '8r6x-6una.csv' # Esto asumiendo que ya descarguè el archivo al disco
                       # en la misma carpeta del proyecto
df = pd.read_csv(ruta)

################################
##### CALCULOS

# Cuantas vias tienen puentes 
total_vias = df['codigovia'].nunique()

# Longitud total de todos los puentes (en metros)
longitud_total = df['longitud'].sum()

# cuantos puentes hay en los tres estados
puentes_por_estado = df['estadoest'].value_counts().reset_index()

#Renombramos  las columnas
puentes_por_estado.columns = ['Estado estructural', 'Cantidad']

# sumamos todos los puentes de todos los estados
total_puentes = puentes_por_estado['Cantidad'].sum()

# para ver cuantos puentes malos hay 
estado_malo = puentes_por_estado[puentes_por_estado['Estado estructural'] == 'MALO']
puentes_malos = estado_malo['Cantidad'].sum()

# Para hacer la grafica organizamos ascendente para que la barra mas larga esté de primera
grafico_estado = puentes_por_estado.sort_values('Cantidad', ascending=True)

################################
# VISUALIZACION

# Para el titulo de la pagina
st.set_page_config(page_title='Puentes del Valle', layout='wide')
#Titulo principal
st.title('Puentes de la red vial departamental del Valle del Cauca')
st.caption('Fuente: Registro de Puentes en la Red Vial Departamental - Gobernación del Valle del Cauca, publicado en Datos Abiertos Colombia: https://www.datos.gov.co/d/8r6x-6una')
st.header('¿En qué estado estructural se encuentran los puentes de la red vial departamental del Valle del Cauca?', divider='orange')

# Una pequeña descripcion de los datos
st.text('El conjunto de datos registra los puentes de las vías departamentales del Valle del Cauca, con su longitud, ancho, número de luces y su estado estructural y superficial. Esta aplicación muestra cuántos puentes hay, cuánto miden en total y en qué estado estructural se encuentran.')

## dos filas de dos columnas 
col1, col2 = st.columns(2)
with col1:
    st.metric('Puentes registrados', f'{total_puentes} puentes')
with col2:
    st.metric('Longitud total de los puentes', f'{longitud_total:.2f} m')

col3, col4 = st.columns(2)
with col3:
    st.metric('Vías con puentes', f'{total_vias} vías')
with col4:
    st.metric('Puentes en estado estructural malo', f'{puentes_malos} puentes')

# agrupamos los puentes por estado estructural 
st.subheader('Cantidad de puentes según su estado estructural')
# a la izquierda la tabla de puentes y a la derecha de la grafica 
col5, col6 = st.columns(2)
with col5:
    st.dataframe(puentes_por_estado, hide_index=True)
with col6:
    fig_estado = px.bar(
        grafico_estado,
        x='Cantidad',
        y='Estado estructural',
        text='Cantidad',
        title='Cantidad de puentes por estado estructural',
        labels={'Cantidad': 'Cantidad de puentes', 'Estado estructural': 'Estado estructural'}
    )
    st.plotly_chart(fig_estado, width='stretch')

## para consultar los puentes or su estado
st.subheader('Consultar puentes por estado estructural')

# lista organizada de los estados de los puentes 
estados = df['estadoest'].sort_values().unique().tolist()
estado = st.selectbox('Estado estructural', ['Todos'] + estados)

# si se elige un estado solo se muestran los de ese estado 
puentes = df
if estado != 'Todos':
    puentes = puentes[puentes['estadoest'] == estado]

# mostramos columnas en manera ascendente y en longitud descendente y redondeado a 2 decimales 
tabla_puentes = puentes[['nombre', 'codigovia', 'longitud', 'anchotable', 'numluces', 'estadosup', 'estadoest']]
tabla_puentes = tabla_puentes.sort_values('longitud', ascending=False).round(2)
tabla_puentes.columns = ['Puente', 'Código de vía', 'Longitud (m)', 'Ancho del tablero (m)', 'Número de luces', 'Estado superficial', 'Estado estructural']
st.dataframe(tabla_puentes, hide_index=True)
