import streamlit as st
import pandas as pd
import pickle

# --- COMPLETELY DIFFERENT UI DESIGN ---
st.set_page_config(page_title="Retention Dashboard", page_icon="🌍", layout="centered")
st.title("🌍 Traveler Retention AI Dashboard")
st.write("Use this tool to analyze if a traveler is at risk of churning.")
st.markdown("---")

# Load Model
@st.cache_resource
def load_model():
    with open('model.pkl', 'rb') as file:
        return pickle.load(file)

try:
    model = load_model()
except Exception as e:
    st.error("Please upload the model.pkl file to your repository.")
    st.stop()

st.markdown("### 📋 Enter Traveler Information")

# --- NO SIDEBAR: We are using columns on the main page instead! ---
col1, col2 = st.columns(2)

with col1:
    # Using number_input instead of slider
    age = st.number_input("Traveler's Age", min_value=18, max_value=90, value=30)
    # Using radio buttons instead of selectbox
    frequent_flyer = st.radio("Frequent Flyer Status", ["Yes", "No"])
    income_class = st.selectbox("Annual Income Tier", [1, 2, 3, 4, 5])

with col2:
    services_opted = st.number_input("Total Services Opted", min_value=1, max_value=10, value=2)
    social_media = st.radio("Social Media Synced?", ["Yes", "No"])
    booked_hotel = st.radio("Recently Booked a Hotel?", ["Yes", "No"])

# Convert text answers to 1s and 0s for the model
frequent_flyer_val = 1 if frequent_flyer == "Yes" else 0
social_media_val = 1 if social_media == "Yes" else 0
booked_hotel_val = 1 if booked_hotel == "Yes" else 0

# --- IMPORTANT: Ensure these match HIS Jupyter Notebook X.columns exactly ---
data = {
    'Age': age,
    'FrequentFlyer': frequent_flyer_val,
    'AnnualIncomeClass': income_class,
    'ServicesOpted': services_opted,
    'AccountSyncedToSocialMedia': social_media_val,
    'BookedHotelOrNot': booked_hotel_val
}

input_df = pd.DataFrame(data, index=[0])

st.markdown("---")

# --- DIFFERENT BUTTON AND RESULTS DISPLAY ---
if st.button("Analyze Retention Risk", use_container_width=True):
    prediction = model.predict(input_df)
    prediction_proba = model.predict_proba(input_df)
    
    st.markdown("### 📊 AI Analysis Results")
    
    # Using st.warning and st.info instead of st.error and st.success
    if prediction[0] == 1:
        st.warning("⚠️ **CHURN ALERT:** This traveler is highly likely to leave.")
        # Using a sleek metric display instead of standard text
        st.metric(label="Churn Probability", value=f"{prediction_proba[0][1] * 100:.1f}%")
    else:
        st.info("✅ **RETENTION LIKELY:** This traveler is currently safe.")
        st.metric(label="Retention Probability", value=f"{prediction_proba[0][0] * 100:.1f}%")