
import streamlit as st

st.title("FraudShield HTML Rendering Test")
st.write("Streamlit version:", st.__version__)

st.subheader("Test 1 - Markdown HTML")

st.markdown(
    '<div style="background:#2563eb;color:white;padding:20px;border-radius:10px;">'
    'HTML rendering using st.markdown is working'
    '</div>',
    unsafe_allow_html=True
)

st.subheader("Test 2 - Native HTML")

st.html(
    '<div style="background:#059669;color:white;padding:20px;border-radius:10px;">'
    'HTML rendering using st.html is working'
    '</div>'
)
