import streamlit as st
import pandas as pd
import plotly.express as px


# st.title('Superstore Analysis')
# # color1 = st.color_picker("#f900cf")
# # st.write("The current color is", color1)
# dataframe = pd.read_excel("C:\\Users\\DELL\\Downloads\\sample_-_superstore.xls") # or pd.read_excel(uploaded_file)
# st.write(dataframe)
# st.subheader('Data Summary')
# st.subheader('Raw data')
# st.write(dataframe.head())
st.title("Data vizualization App")
st.set_page_config(page_title="Data Viz App", layout="wide")

## Hide the dataset 

with st.expander("Click to see your Dataset"):
    df = pd.read_excel("C:\\Users\\DELL\\Downloads\\sample_-_superstore.xls")
    st.write(df)

count_order, count_product_id, count_customer, total_sales,tot_qua, net_rev,total_profit = st.columns(7)

with count_order:
    st.metric("Total Orders", df["Order ID"].nunique())
with count_product_id:
    st.metric("Total Products", df["Product ID"].nunique())  
with count_customer:
    st.metric("Total Customers", df["Customer ID"].nunique())
with total_sales:
    st.metric("Total Sales", f"${df['Sales'].sum():,.2f}")
with tot_qua:   
    st.metric("Total Quantity", f"{df['Quantity'].sum():,.0f}")   
with net_rev:   
    df["Net Revenue"] = (df["Sales"] * df["Quantity"]) - (df["Discount"]* df["Sales"] * df["Quantity"])
    st.metric("Net Revenue", f"{df['Net Revenue'].sum():,.2f}")
with total_profit:
    st.metric("Total Profit", f"${df['Profit'].sum():,.2f}")



table_col, chart_col = st.columns(2)
#  ------------------------------------------first column---------------------------
with table_col:
    sale_tab, profit_tab,customer_tab = st.tabs(["Sales by Category", "Profit by Category","Sales By Customers"])

    # ----------------------------sales by category---------------------------
    with sale_tab:
        st.header("Sales by Category")
        sales_category = df.groupby("Category")["Sales"].sum().sort_values(ascending=False) #.reset_index()
        st.dataframe(sales_category)

        st.subheader('Revenue By Products in Sub-Category')
        subcat_sales = df.groupby('Sub-Category')['Sales'].sum()
        # st.markdown(f":blue[### Sales by Sub-Category]")
        st.dataframe(subcat_sales)
    customer_tab,product_tab = st.tabs(['Customer Sales','Product_ Sales'])
    with customer_tab:
        st.subheader('Top 5 Sales Contributors')
        sales_sum = df.groupby('Customer Name')['Profit'].sum().nlargest(5).sort_values(ascending=False) 
        st.bar_chart(sales_sum,color='green')

        st.subheader('Least 5 Sales Contributors')
        sales_sum = df.groupby('Customer Name')['Profit'].sum().nsmallest(5).sort_values(ascending=False) 
        st.bar_chart(sales_sum,color='red')
    # ----------------------------profit by category---------------------------
    with profit_tab:
        st.header("Profit by Category")
        profit_category = df.groupby("Category")["Profit"].sum().sort_values(ascending=False) #.reset_index()
        st.dataframe(profit_category)

        st.header('Top 5 Products by Profit')
        product_profit = df.groupby("Product Name")['Profit'].sum().nlargest(5).sort_values(ascending = False)
        st.bar_chart(product_profit)

        
        st.header('Least 5 by Profit')
        product_profit = df.groupby("Product Name")['Profit'].sum().nsmallest(5).sort_values(ascending = False)
        st.bar_chart(product_profit,color="red")


timeseries_col, piechart_col = st.columns(2)
#  ------------------------------------------second column---------------------------
with timeseries_col:
    st.header("Sales Over Time")
    df["Order Date"] = pd.to_datetime(df["Order Date"])
    sales_time = df.groupby("Order Date")["Sales"].sum().sort_values(ascending=False)
    st.line_chart(sales_time)


# st.subheader('Population Of Customer By Region')
# region_counts = dataframe['Region'].value_counts()
# st.bar_chart(region_counts,color ="green")

# # st.subheader('Sales by Category')
# # sales_by_category = dataframe.groupby('Category')['Sales'].sum()    
# # st.bar_chart(sales_by_category,color = "orange")

# st.subheader("Population of Segment by Region")
# segment_by_region= dataframe.groupby('Segment')['Region'].count()    
# st.bar_chart(segment_by_region,color = "green")

# st.subheader('Sales of products by Category')
# cat_sales = dataframe.groupby('Category')['Sales'].sum()
# st.bar_chart(cat_sales,color = "orange")

# st.subheader('Sales of products in Sub-Category')
# subcat_sales = dataframe.groupby('Sub-Category')['Sales'].sum()
# # st.markdown(f":blue[### Sales by Sub-Category]")
# st.dataframe(subcat_sales)


# Exploratory Data Analysis (EDA)
# Descriptive Analysis
# Learn about the distribution of sales, profits, and other numerical variables.
# Learn Joins and merges 
# wireframes- how you want your dashboard to look 
