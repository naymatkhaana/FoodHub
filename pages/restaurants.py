import streamlit as st

from data.restaurants import restaurants
from components.cards import restaurant_card


def show_restaurants():

    st.title("🍽 Restaurants")

    search = st.text_input(
        "Search Restaurant"
    )

    cols = st.columns(3)

    i = 0

    for r in restaurants:

        if search.lower() in r["name"].lower():

            with cols[i % 3]:

                restaurant_card(r)

                if st.button(
                    "Add to Cart",
                    key=r["name"]
                ):

                    st.session_state.cart.append(
                        r["name"]
                    )

            i += 1