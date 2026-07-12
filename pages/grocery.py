import streamlit as st

from data.grocery import groceries
from components.cards import grocery_card


def show_grocery():

    st.title("🥑 Groceries")

    cols = st.columns(4)

    i = 0

    for item in groceries:

        with cols[i % 4]:

            grocery_card(item)

            if st.button(
                "Add",
                key=item[1]
            ):

                st.session_state.cart.append(
                    item[1]
                )

        i += 1