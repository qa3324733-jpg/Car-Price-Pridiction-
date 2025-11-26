import streamlit as st
import pandas as pd
import pickle
import xgboost as xgb

# Load the trained model
with open(r'D:\car price\car_price_predictor_best_xgb_model.pkl', 'rb') as file:
    model = pickle.load(file)

# Streamlit UI setup with custom colors and layout
st.markdown(
    """
    <style>
    /* Set a beautiful background image */
    .stApp {
        background-image: url("https://your-image-url.com/background.jpg");
        background-size: cover;
        background-position: center;
        min-height: 100vh;
        font-family: 'Arial', sans-serif;
    }

    h1 {
        text-align: center;
        font-family: 'Arial', sans-serif;
        color: #fff; /* White color for title */
        font-size: 50px;
        font-weight: bold;
        text-shadow: 2px 2px 5px rgba(0, 0, 0, 0.7); /* Title shadow effect */
        margin-top: 20px;
        padding: 20px;
        background-color: rgba(46, 204, 113, 0.7); /* Green background for title */
        border-radius: 10px;
    }

    /* Car logo on the left side */
    .logo-container {
        display: flex;
        justify-content: center;
        align-items: center;
        margin-bottom: 40px;
    }

    .logo-container img {
        width: 120px;
        height: 120px;
        border-radius: 50%;
        box-shadow: 0px 4px 15px rgba(0, 0, 0, 0.5);
    }

    /* Main form container */
    .form-container {
        background-color: rgba(255, 255, 255, 0.9);
        padding: 40px;
        border-radius: 20px;
        box-shadow: 0px 8px 16px rgba(0, 0, 0, 0.2);
        width: 70%;
        margin-top: 20px;
    }

    /* Layout for side-by-side inputs */
    .main-container {
        display: flex;
        justify-content: center;
        align-items: flex-start;
        height: auto;
        margin-top: 40px;
    }

    /* Adjust columns */
    .col-container {
        display: flex;
        gap: 40px;
    }

    .stNumberInput input, .stSelectbox select, .stTextInput input {
        border-radius: 15px;
        background-color: #f2f2f2;
        padding: 12px;
        font-size: 14px;
        box-shadow: 0px 4px 6px rgba(0, 0, 0, 0.1);
        border: 2px solid #ccc;
    }

    .stNumberInput input:focus, .stSelectbox select:focus, .stTextInput input:focus {
        border-color: #3498DB; /* Blue border on focus */
    }

    /* Style the prediction button */
    .stButton button {
        background-color: #3498DB; /* Blue button color */
        color: white;
        font-size: 18px;
        padding: 14px 24px;
        border-radius: 12px;
        box-shadow: 0px 4px 6px rgba(0, 0, 0, 0.2);
        cursor: pointer;
        transition: all 0.3s ease-in-out;
    }

    .stButton button:hover {
        background-color: #2980B9; /* Darker blue on hover */
        transform: scale(1.05); /* Slightly enlarge the button */
    }

    /* Add spacing for the form inputs */
    .stTextInput, .stNumberInput, .stSelectbox {
        margin-bottom: 20px;
    }

    /* Display prediction result in a styled box */
    .result-container {
        background-color: #2ecc71; /* Green background */
        color: white;
        font-weight: bold;
        padding: 15px;
        border-radius: 10px;
        font-size: 20px;
        text-align: center;
        width: 100%;
        margin-top: 20px;
    }

    </style>
    """,
    unsafe_allow_html=True
)

# Display the car logo on the top
st.markdown('<div class="logo-container"><img src="https://your-image-url.com/car-logo.jpg" alt="Car Logo"></div>', unsafe_allow_html=True)

# Title with green background and white text
st.markdown('<h1>🚗 Car Price Prediction 💰</h1>', unsafe_allow_html=True)

# Create the form container with custom styling
with st.container():
    st.markdown('<div class="form-container">', unsafe_allow_html=True)

    # Create two columns for input fields (side by side)
    col1, col2 = st.columns(2)

    with col1:
        year = st.number_input('Year of Manufacture', min_value=2000, max_value=2025, value=2015)
        present_price = st.number_input('Present Price (in lakhs)', min_value=0.0, value=6.5)
        kms_driven = st.number_input('Kms Driven', min_value=0, value=20000)

    with col2:
        owner = st.selectbox('Number of Owners', [0, 1, 2, 3])
        fuel_type = st.selectbox('Fuel Type', ['Petrol', 'Diesel'])
        seller_type = st.selectbox('Seller Type', ['Individual', 'Dealer'])
        transmission = st.selectbox('Transmission Type', ['Manual', 'Automatic'])

    # Close the form container div tag
    st.markdown('</div>', unsafe_allow_html=True)

# Convert inputs into a DataFrame for prediction
input_data = pd.DataFrame({
    'Year': [year],
    'Present_Price': [present_price],
    'Kms_Driven': [kms_driven],
    'Owner': [owner],
    'Fuel_Type_Diesel': [1 if fuel_type == 'Diesel' else 0],
    'Fuel_Type_Petrol': [1 if fuel_type == 'Petrol' else 0],
    'Seller_Type_Individual': [1 if seller_type == 'Individual' else 0],
    'Transmission_Manual': [1 if transmission == 'Manual' else 0]
})

# Prediction button with custom style
if st.button('Predict Price'):
    # Make the prediction
    predicted_price = model.predict(input_data)
    st.markdown(f'<div class="result-container">Predicted Car Price: ₹{predicted_price[0]:.2f} Lakhs</div>', unsafe_allow_html=True)
