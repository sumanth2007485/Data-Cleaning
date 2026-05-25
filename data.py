import pandas as pd
import streamlit as st
df=pd.read_csv('data.csv')
st.title('Dashboard')
st.write(df)
avg=df['Calories'].mean()
st.metric('average ',round(avg,1))
st.bar_chart(df['Calories'])
