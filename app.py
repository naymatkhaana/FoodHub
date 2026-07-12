import streamlit as st
from streamlit_option_menu import option_menu

from pages.home import show_home
from pages.restaurants import show_restaurants
from pages.grocery import show_grocery
from pages.offers import show_offers
from pages.profile import show_profile

st.set_page_config(
    page_title="FoodHub",
    page_icon="🍔",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Load CSS
with open("styles/style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

if "cart" not in st.session_state:
    st.session_state.cart = []

selected = option_menu(
    None,
    ["Home","Restaurants","Groceries","Offers","Profile"],
    icons=[
        "house",
        "shop",
        "basket",
        "gift",
        "person-circle"
    ],
    orientation="horizontal"
)

if selected=="Home":
    show_home()

elif selected=="Restaurants":
    show_restaurants()

elif selected=="Groceries":
    show_grocery()

elif selected=="Offers":
    show_offers()

elif selected=="Profile":
    show_profile()