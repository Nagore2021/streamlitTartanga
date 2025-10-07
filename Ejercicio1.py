import streamlit as st
import pandas as pd
import numpy as np

st.title("Ejercicio 1: Mi primera aplicación web con Streamlit")  # "El comando st.title() crea un título grande en la parte superior de la app


datos = pd.DataFrame(
	np.random.randn(20, 3), #20 filas y 3 columnas , valores entre -1 y 1
	columns = ['a', 'b', 'c'])


st.line_chart(datos)  #Gráfico de líneas
st.dataframe(datos)  #Tabla interactiva con scroll, Muestra los datos en formato tabla. 
