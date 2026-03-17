import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

st.set_page_config(page_title="Data Analysis Dashboard", layout="wide")

st.title("📊 My Analysis Project")
st.markdown("This app demonstrates data analysis using **Pandas**, **NumPy**, and **Streamlit**.")

# 2. Sidebar for User Input
st.sidebar.header("Settings")
data_size = st.sidebar.slider("Number of Data Points", 10, 500, 100)

# 3. Data Processing with NumPy & Pandas
# Generate random data using NumPy
data = np.random.randn(data_size, 3)
df = pd.DataFrame(data, columns=['Metric A', 'Metric B', 'Metric C'])

# 4. Displaying Data
st.subheader("Raw Data Summary")
st.write(df.describe())

# 5. Visualizations
col1, col2 = st.columns(2)

with col1:
    st.subheader("Line Chart (Trend Analysis)")
    st.line_chart(df)

with col2:
    st.subheader("Area Chart (Volume)")
    st.area_chart(df)

st.subheader("Bar Chart (Comparison)")
st.bar_chart(df['Metric A'])

# 6. Interactive Filter
selected_col = st.selectbox("Select a column to view in detail:", df.columns)
st.write(f"Showing details for {selected_col}")
st.line_chart(df[selected_col])