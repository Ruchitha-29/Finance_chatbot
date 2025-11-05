import streamlit as st
import plotly.graph_objects as go

def show_investment_growth(income, expenses):
    savings = income - expenses
    years = list(range(1, 11))
    balance = [savings * ((1 + 0.08) ** y) for y in years]

    fig = go.Figure()
    fig.add_trace(go.Scatter(x=years, y=balance, mode='lines+markers', name='Projected Savings'))
    fig.update_layout(title="Projected Savings Growth (10 years)", xaxis_title="Years", yaxis_title="₹ Amount")
    st.plotly_chart(fig, use_container_width=True)
