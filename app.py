"""Streamlit entry point for the local Procurement Intelligence MVP."""
import streamlit as st

st.set_page_config(page_title="Procurement Intelligence", page_icon="🧱", layout="wide")
st.title("Procurement Intelligence")
st.caption("Локальная аналитика прайс-листов поставщиков строительных смесей")
st.info(
    "Каркас приложения. Импорт, нормализация, сопоставление и сравнение цен "
    "будут добавляться по спринтам."
)
st.subheader("MVP status")
st.write(
    "- [ ] Import and validation\n"
    "- [ ] Product normalization\n"
    "- [ ] Technical matching\n"
    "- [ ] Price analytics\n"
    "- [ ] XLSX export"
)
st.caption("Рабочая категория: цементные плиточные клеи — гипотеза до проверки реальных прайсов.")
