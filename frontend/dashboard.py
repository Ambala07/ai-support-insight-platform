import streamlit as st
import requests
import pandas as pd
import matplotlib.pyplot as plt

API_URL = "http://backend:8000"

st.title("AI Customer Support Insight Dashboard")

response = requests.get(
    f"{API_URL}/insights"
)

insights = response.json()

st.metric(
    "Total Tickets",
    insights["total_tickets"]
)

st.metric(
    "Negative Tickets",
    insights["negative_tickets"]
)

st.subheader("Top Issue Categories")

categories = insights["categories"]

fig, ax = plt.subplots()

ax.bar(
    categories.keys(),
    categories.values()
)

st.pyplot(fig)

st.subheader("All Tickets")

tickets_response = requests.get(
    f"{API_URL}/tickets"
)

tickets = tickets_response.json()

df = pd.DataFrame(tickets)

st.dataframe(df)