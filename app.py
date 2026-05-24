import streamlit as st
import pandas as pd
from openai import OpenAI

st.set_page_config(
    page_title="Claude AI Power BI Agent",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Claude AI Power BI Analytics Agent")

# Load dataset
df = pd.read_csv("merged_sales_data.csv")

# KPIs
total_sales = df["Amount"].sum()
total_profit = df["Profit"].sum()
total_orders = df["Order ID"].nunique()

col1, col2, col3 = st.columns(3)

col1.metric("Total Sales", f"₹{total_sales:,.0f}")
col2.metric("Total Profit", f"₹{total_profit:,.0f}")
col3.metric("Total Orders", total_orders)

# Charts
st.subheader("Sales by Category")
st.bar_chart(df.groupby("Category")["Amount"].sum())

st.subheader("Profit by State")
st.bar_chart(df.groupby("State")["Profit"].sum())

# OpenRouter Claude Client
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key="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"
)

# Common Questions
questions = [
    "What are the total sales?",
    "Which category performs best?",
    "Which state generates highest profit?",
    "Give me business insights from this data.",
    "What trends do you observe?"
]

selected = st.selectbox("Choose a common question", questions)

custom_question = st.text_input(
    "Or ask your own question",
    value=selected
)

if st.button("Ask Claude AI"):

    with st.spinner("Analyzing data with Claude AI..."):

        summary = df.describe(include='all').to_string()

        prompt = f"""
You are a business analyst AI.

Dataset Summary:
{summary}

User Question:
{custom_question}

Provide concise business insights.
"""

        try:
            response = client.chat.completions.create(
                model="anthropic/claude-3-haiku",
                messages=[
                    {"role": "user", "content": prompt}
                ]
            )

            answer = response.choices[0].message.content

            st.subheader("Claude AI Insights")
            st.write(answer)

        except Exception as e:
            st.error(f"AI Error: {e}")
