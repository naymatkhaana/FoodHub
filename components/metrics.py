import streamlit as st

def metrics():

    c1,c2,c3,c4 = st.columns(4)

    c1.metric(
        "🍔 Orders",
        "12.4K",
        "+15%"
    )

    c2.metric(
        "🚚 Deliveries",
        "8.2K",
        "+10%"
    )

    c3.metric(
        "⭐ Rating",
        "4.9",
        "+0.2"
    )

    c4.metric(
        "🛒 Customers",
        "5.3K",
        "+18%"
    )