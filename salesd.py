import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(page_title="sales Dashboard",layout="wide")
st.title("Business Sales Analytics Dashboard")
st.markdown("Analyzing revenue trends,top products,and regional performance.")
@st.cache_data
def load_data():
    df = pd.read_csv('data.csv', encoding='ISO-8859-1')
    df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])
    df = df[(df['Quantity'] > 0) & (df['UnitPrice'] > 0)]
    df['Revenue'] = df['Quantity'] * df['UnitPrice']
    df['MonthYear'] = df['InvoiceDate'].dt.to_period('M').astype(str)
    return df
df = load_data()

st.sidebar.header("Filter Data")
country_filter=st.sidebar.multiselect("Select country",options=df['Country'].unique(),default=df['Country'].unique())
filtered_df=df[df['Country'].isin(country_filter)]

 #KPI calculations
total_revenue=filtered_df['Revenue'].sum()
total_orders=filtered_df['InvoiceNo'].nunique()
avg_order_value=total_revenue/total_orders
total_customers=filtered_df['CustomerID'].nunique()
col1,col2,col3,col4=st.columns(4)
col1.metric("Total Revenue",f"${total_revenue:,.2f}")
col2.metric("Total Orders",f"{total_orders}")
col3.metric("Avg Order Value",f"${avg_order_value:,.2f}")   
col4.metric("Unique Customers",f"{total_customers}") 

st.divider()

left_col,right_col=st.columns(2)
with left_col:
    st.subheader("Monthly Revenue Trend")
    months=filtered_df.groupby('MonthYear')['Revenue'].sum().reset_index()
    fig_line=px.line(months,x='MonthYear',y='Revenue',markers=True,template='plotly_white',color_discrete_sequence=['#00CC96'])
    st.plotly_chart(fig_line,use_container_width=True)

with right_col:
    st.subheader("Top 10 Products by Revenue")
    top_products=filtered_df.groupby('Description')['Revenue'].sum().nlargest(10).reset_index()
    fig_bar=px.bar(top_products,x='Revenue',y='Description',orientation='h',template='plotly_white',color_discrete_sequence=['#AB63FA'])
    st.plotly_chart(fig_bar,use_container_width=True)
    fig_bar.update_layout(yaxis={'categoryorder':'total ascending'})

st.subheader("Regional Performance(Revenue by Country)")
country_sales=filtered_df.groupby('Country')['Revenue'].sum().sort_values(ascending=False)
fig_map=px.choropleth(country_sales.reset_index(),locations='Country',locationmode='country names',color='Revenue',hover_name='Country',color_continuous_scale=px.colors.sequential.Plasma)
st.plotly_chart(fig_map,use_container_width=True)

st.divider()
st.subheader("Key Business Insights")
col_a,col_b=st.columns(2)

with col_a:
    # country_sales is a Series, so use index[0] for the top country
    st.write(f"**Top Performing Country:** {country_sales.index[0]}")
    st.write(f"**Highest Selling Product:** {top_products.iloc[0]['Description']}")
with col_b:
    # Define monthly_sales for peak month calculation
    monthly_sales = filtered_df.groupby('MonthYear')['Revenue'].sum().reset_index()
    peak_month = monthly_sales.loc[monthly_sales['Revenue'].idxmax()]['MonthYear']
    st.write(f"**Peak Sales Month:** {peak_month}")
    st.write(f"**Revenue Concentration:** The top 10 products generate {(top_products['Revenue'].sum() / total_revenue * 100):.1f}% of total revenue.")