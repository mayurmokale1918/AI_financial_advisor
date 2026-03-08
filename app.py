import streamlit as st
import pandas as pd 
from financial_logic import calculate_savings
from ai_advisor import get_advice
st.set_page_config(page_title="AI Financial Advisor", page_icon="💰")
st.markdown(
    """
    <style>
    .stApp {
        background: linear-gradient(to right, #4facfe, #00f2fe);
    }
    h1 {
        color: darkblue;
        text-align: center;
    }
    </style>
    """,
    unsafe_allow_html=True
)

st.title("AI Financial Advisor")
st.markdown(
"""
<div style="background-color:white;padding:25px;border-radius:10px;">
""",
unsafe_allow_html=True)
st.subheader("Smart AI tool to help you manage your money 💡")

income = st.number_input("Enter Monthly Income")
expenses = st.number_input("Enter Monthly Expenses")

if st.button("Check Financial Advice"):
    savings = income - expenses

    if savings > 0:
        st.success("You are saving money every month 🎉")
    else:
        st.warning("Your expenses are more than your income ⚠️")

    data = {
        "Category": ["Income", "Expenses"],
        "Amount": [income, expenses]
    }

    df = pd.DataFrame(data)

    st.bar_chart(df.set_index("Category"))

    st.write("Savings:", savings)

    prompt = f"My income is {income} and expenses are {expenses}. Give financial advice."

    advice = get_advice(prompt)

    st.subheader("AI Advice")
    st.write(advice)
