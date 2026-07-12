import streamlit as st

def show_home():

    st.markdown("""
    <div class='hero'>
        <h1>🍔 FoodHub</h1>
        <h2>Food & Grocery Delivery</h2>
        <p>Fresh food delivered in minutes.</p>
    </div>
    """,unsafe_allow_html=True)

    c1,c2,c3,c4=st.columns(4)

    c1.metric("🍴 Restaurants","150+")
    c2.metric("🛒 Products","5000+")
    c3.metric("🚚 Avg Delivery","25 min")
    c4.metric("⭐ Rating","4.9")

    st.markdown("## 🔥 Trending")

    cols=st.columns(4)

    foods=["🍕","🍔","🌮","🍣"]

    names=[
        "Pizza",
        "Burger",
        "Tacos",
        "Sushi"
    ]

    for col,e,n in zip(cols,foods,names):

        col.markdown(f"""
        <div class='food-card'>
            <div class='emoji'>{e}</div>
            <h3>{n}</h3>
        </div>
        """,unsafe_allow_html=True)