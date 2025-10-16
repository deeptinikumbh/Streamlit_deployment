import yfinance as yf
import streamlit as st
st.header("Stock Market Analysis")
dat=yf.Ticker("MSFT")
data=dat.history(period="1mo")
st.dataframe(data)

#text input
#col=st.text_input("Enter the data to visualize","Close")
#st.write(col)
#st.line_chart(data[col])
# dropdown box
options=st.selectbox("Enter the data col to visualize",('Open','High','Low','Close','Volume'))
st.write(options)
st.line_chart(data[options])