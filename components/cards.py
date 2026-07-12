import streamlit as st

def restaurant_card(item):
    st.markdown(f"""<div class="card"><div class="icon">{item['emoji']}</div><h3>{item['name']}</h3><p>⭐ {item['rating']}</p><p>🚚 {item['delivery']}</p><p>⏱ {item['time']}</p></div>""", unsafe_allow_html=True)


def grocery_card(item):
    emoji, name, price = item
    st.markdown(f"""<div class="card grocery"><div class="icon">{emoji}</div><h3>{name}</h3><h2>{price}</h2></div>""", unsafe_allow_html=True)