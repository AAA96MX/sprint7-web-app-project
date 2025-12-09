import plotly.graph_objects as go  # Importación de plotly.graph_objects como go
import streamlit as st
import pandas as pd
import plotly.express as px

# Leer los datos del archivo CSV
car_data = pd.read_csv('vehicles_us.csv')

# crear una casilla de verificación
build_histogram = st.checkbox('Construir un histograma')

if build_histogram:  # si la casilla de verificación está seleccionada
    st.write('Construir un histograma para la columna odómetro')

    # Crear el histograma
    fig = go.Figure(data=[go.Histogram(x=car_data['odometer'])])
    fig.update_layout(title_text='Distribución del Odómetro')

    # Mostrar el gráfico
    st.plotly_chart(fig, use_container_width=True)

# Checkbox para activar el gráfico de dispersión
build_scatterplot = st.checkbox('Construir un gráfico de dispersión')

if build_scatterplot:
    st.write('Construir un gráfico de dispersión para comparar variables')

# Selector con combinaciones predefinidas
comparison = st.selectbox('Elige qué comparar:',
                          ['Precio vs Odómetro', 'Precio vs Año del modelo', 'Odómetro vs Año'])

if comparison == 'Precio vs Odómetro':
    fig = px.scatter(car_data, x="odometer", y="price")
elif comparison == 'Precio vs Año del modelo':
    fig = px.scatter(car_data, x="model_year", y="price")
else:  # Odómetro vs Año
    fig = px.scatter(car_data, x="model_year", y="odometer")

st.plotly_chart(fig, use_container_width=True)
