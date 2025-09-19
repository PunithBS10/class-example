import streamlit as st
import matplotlib.pyplot as pyplot
import numpy as np
import seaborn as sns
import pandas as pd

st.title("hello world")
# Example chart data
chart_data = pd.DataFrame(
    np.random.randn(20, 3),
    columns=['a', 'b', 'c']
)

st.write("Chart data:")
st.write(chart_data)

st.write("Line Chart data:")
st.line_chart(chart_data)

st.write("Bar Chart data:")
st.bar_chart(chart_data)

st.write("Area Chart data:")
st.area_chart(chart_data)

x = np.linspace(0, 10, 100)

t = st.slider("t", 0.0, 10.0, 1.0)

x0 = st.slider("x0", 0.0,np.pi * 2, 0.0)

y = np.sin(x*t + x0)

function_name = st.selectbox("Function", ("sin", "cos", "tan"))
function_dist = {
    "sin": np.sin,
    "cos": np.cos,
    "tan": np.tan
}



if st.checkbox('Show line data'):
    y = function_dist[function_name](x*t + x0)
    st.line_chart(pd.DataFrame({f"{function_name}(x*t + x0)": y}))

