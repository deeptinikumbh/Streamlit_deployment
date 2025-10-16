import pandas as pd
import streamlit as st
import pickle

car_df= pd.read_csv("cars24-car-price (1).csv")

st.header(" A Car Price Prediction System")

st.write(car_df.head())
km_data=st.number_input("Enter thr number for KM driven")
engine_data=st.slider("Set the engine power",500,5000,100)
transmission_type=st.selectbox("Select the transmission type",("Automatic","Manual"))
fuel_type=st.selectbox("Select the fuel type",("Diesel","Petrol","CNG","LPG","Electric"))


#encode the categorical data
encode_dict={
    "fuel_type":{'Diesel':1,'Petrol':2,'CNG':3,'LPG':4,'Electric':5},
    "transmission_type":{'Automatic':1,'Manual':2},

}

fuel_type_encoded=encode_dict['fuel_type'][fuel_type]
transmission_type_encoded=encode_dict['transmission_type'][transmission_type]
# adding a button
def model_predict(km_data,engine_data,transmission_type_encoded,fuel_type_encoded):
    with open('car_pred','rb') as file:
        reg_model = pickle.load(file)
        input_feature=[[2018.0,1,km_data,fuel_type_encoded,transmission_type_encoded,17.0,engine_data,82.44,5.0]]
        return reg_model.predict(input_feature)

if st.button("Predict"):
    price=model_predict(km_data,engine_data,transmission_type_encoded,fuel_type_encoded)
    st.text("Predicted Price of the car is :"+str(price))
