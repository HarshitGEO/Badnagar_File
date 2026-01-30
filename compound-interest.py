import streamlit as st

st.title("Compound Interest Calculator")

p = st.text_input("Principal")
r = st.text_input("Rate (%)")
t = st.text_input("Years")

if st.button("Calculate"):
    if p and r and t:
        p = float(p)
        r = float(r)*12
        t = float(t)

        amount = p * (1 + r/100) ** t
        st.success(f"Final amount: {amount:.0f}")
