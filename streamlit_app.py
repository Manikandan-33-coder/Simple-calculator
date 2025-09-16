import streamlit as st

st.title("Simple Calculator")

# App state: ON or OFF
status = st.radio("Calculator Status:", ["ON", "OFF"])

if status == "ON":
    A = st.number_input("Enter A value:", step=1, format="%d")
    B = st.number_input("Enter B value:", step=1, format="%d")
    operator = st.selectbox("Choose operator", ["+", "-", "*", "/", "Off"])

    if st.button("Calculate"):
        if operator == "+":
            st.success(f"Result: {A + B}")
        elif operator == "-":
            st.success(f"Result: {A - B}")
        elif operator == "*":
            st.success(f"Result: {A * B}")
        elif operator == "/":
            if B != 0:
                st.success(f"Result: {A / B}")
            else:
                st.error("Error: Division by zero is not allowed")
        elif operator == "Off":
            st.warning("Let's Quit")

else:
    st.info("Thakyou 😊")
