import streamlit as st


def show_profile():

    st.title("👤 My Profile")

    st.markdown("""
    ### Ahmed

    📍 New York

    ⭐ Premium Member

    🚚 124 Orders

    ❤️ 18 Favorites

    """)

    st.subheader("Shopping Cart")

    if len(st.session_state.cart) == 0:

        st.info("Cart is empty.")

    else:

        for item in st.session_state.cart:

            st.write("🛒", item)

    st.button("Checkout")