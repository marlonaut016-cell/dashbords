import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(layout="wide")

df = pd.read_csv("car_sales_2024.csv")
df
df["Date"] = pd.to_datetime(df["Date"])
df=df.sort_values("Date")

df["Month"] = df["Date"].apply(lambda x: str(x.year) + "-" + str(x.month))
month = st.sidebar.selectbox("Mes", df["Month"].unique())

df_filtered = df[df["Month"] == month]

col1, col2 = st.columns(2)
col3, col4, col5 = st.columns(3)

fig_date = px.bar(df_filtered, x="Date", y="Units Sold", color="Salesperson", title="Faturamento Mensal")
col1.plotly_chart(fig_date)

fig_prod = px.bar(df_filtered, x="Units Sold", y="Car Model", 
                  color="Salesperson", title="Faturamento por Modelo", orientation="h")
col2.plotly_chart(fig_prod)


salesperson_total = df_filtered.groupby("Salesperson") [["Units Sold"]].sum().reset_index()
fig_salesperson = px.bar(salesperson_total, x="Salesperson", y="Units Sold", 
                          title="Impacto no Faturamento por vendedor")
col3.plotly_chart(fig_salesperson)



fig_salesperson = px.pie(salesperson_total, values="Units Sold", names="Salesperson",
                          title="Impacto no Faturamento por vendedor")
col4.plotly_chart(fig_salesperson)
