import streamlit as st

from data.offers import offers


def show_offers():

    st.title("🎁 Today's Offers")

    for title, subtitle in offers:

        st.markdown(f"""

        <div class="offer">

        <h2>{title}</h2>

        <p>{subtitle}</p>

        </div>

        """, unsafe_allow_html=True)