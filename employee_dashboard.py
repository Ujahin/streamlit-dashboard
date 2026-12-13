import streamlit as st
import plotly.express as px
import pandas as pd
import numpy as np

# Page setup
st.set_page_config(page_title="Employee Dashboard", layout="wide")

# Navy background
st.markdown("""
<style>
    .stApp { background-color: #0F1B2D; color: #E8EEF7; }
    [data-testid="stSidebar"] { background-color: #16263D; }
    h1, h2, h3, p, label { color: #E8EEF7; }
    div[data-testid="stMetric"] {
        background-color: #16263D;
        border-left: 5px solid #4FC3F7;
        border-radius: 8px;
        padding: 12px;
    }
    div[data-testid="stMetricValue"] { color: #4FC3F7; }
</style>
""", unsafe_allow_html=True)

# Sample data
np.random.seed(42)
data = pd.DataFrame({
    'Employee Id': range(1, 101),
    'Experience years': np.random.randint(2, 15, 100),
    'Salary': np.random.randint(50000, 100000, 100),
    'Age': np.random.randint(20, 40, 100),
    'Department': np.random.choice(['HR', 'IT', 'Finance', 'Marketing'], 100),
    'Gender': np.random.choice(['Male', 'Female'], 100),
    'Performance Rating': np.random.randint(1, 6, 100)
})

# Sidebar filter (only one)
st.sidebar.header("Filter")
departments = st.sidebar.multiselect(
    "Department",
    options=data['Department'].unique(),
    default=data['Department'].unique()
)
df = data[data['Department'].isin(departments)]

# Title
st.title("Employee Analytics Dashboard")

if df.empty:
    st.warning("Please select at least one department.")
    st.stop()

# KPIs
st.subheader("Key Numbers")

col1, col2, col3, col4 = st.columns(4)
col1.metric('Total Employees', len(df))
col2.metric('Average Salary', f"${df['Salary'].mean():,.0f}")
col3.metric('Highest Salary', f"${df['Salary'].max():,.0f}")
col4.metric('Total Payroll', f"${df['Salary'].sum():,.0f}")

col5, col6, col7, col8 = st.columns(4)
col5.metric('Average Experience (Years)', round(df['Experience years'].mean(), 1))
col6.metric('Average Age', round(df['Age'].mean(), 1))
col7.metric('Average Performance', round(df['Performance Rating'].mean(), 2))
col8.metric('Female Employees', f"{(df['Gender'] == 'Female').mean() * 100:.0f}%")

# Charts row 1
st.subheader('Salary vs Experience By Department')
fig1 = px.scatter(df, x='Experience years', y='Salary', color='Department',
                  hover_data=['Employee Id'], template='plotly_dark')
st.plotly_chart(fig1, use_container_width=True)

col_a, col_b = st.columns(2)

with col_a:
    st.subheader('Department Distribution')
    fig2 = px.histogram(df, x='Department', color='Department', template='plotly_dark')
    st.plotly_chart(fig2, use_container_width=True)

with col_b:
    st.subheader('Employee Share by Department')
    counts = df['Department'].value_counts().reset_index()
    counts.columns = ['Department', 'Employees']
    fig3 = px.pie(counts, names='Department', values='Employees', template='plotly_dark')
    st.plotly_chart(fig3, use_container_width=True)

# Charts row 2
col_c, col_d = st.columns(2)

with col_c:
    st.subheader('Average Salary by Department')
    avg_salary = df.groupby('Department')['Salary'].mean().reset_index()
    fig4 = px.bar(avg_salary, x='Department', y='Salary', color='Department',
                  template='plotly_dark')
    st.plotly_chart(fig4, use_container_width=True)

with col_d:
    st.subheader('Salary Spread by Department')
    fig5 = px.box(df, x='Department', y='Salary', color='Department', template='plotly_dark')
    st.plotly_chart(fig5, use_container_width=True)

# Charts row 3
col_e, col_f = st.columns(2)

with col_e:
    st.subheader('Age Distribution')
    fig6 = px.histogram(df, x='Age', nbins=10, template='plotly_dark')
    st.plotly_chart(fig6, use_container_width=True)

with col_f:
    st.subheader('Performance Ratings')
    ratings = df['Performance Rating'].value_counts().sort_index().reset_index()
    ratings.columns = ['Rating', 'Employees']
    fig7 = px.bar(ratings, x='Rating', y='Employees', template='plotly_dark')
    st.plotly_chart(fig7, use_container_width=True)

# Department summary table
st.subheader('Department Summary')
summary = df.groupby('Department').agg(
    Employees=('Employee Id', 'count'),
    Avg_Salary=('Salary', 'mean'),
    Avg_Experience=('Experience years', 'mean'),
    Avg_Performance=('Performance Rating', 'mean')
).round(1).reset_index()
st.dataframe(summary, use_container_width=True, hide_index=True)

# Raw data
st.subheader('Employee Data')
st.dataframe(df)
