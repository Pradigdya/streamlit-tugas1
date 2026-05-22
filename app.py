import streamlit as st


st.title("Sistem Rekomendasi Laptop Sederhana")


st.write("Sistem Cerdas berbasis Rule (IF-ELSE)")

budget = st.selectbox(
    "Pilih Budget Anda:",
    ["< 5 Juta", "5 - 10 Juta", "> 10 Juta"]
)

kebutuhan = st.selectbox(
    "Pilih Kebutuhan:",
    ["Office", "Gaming", "Editing", "Programming"]
)

if st.button("Dapatkan Rekomendasi"):

    if budget == "< 5 Juta":
        if kebutuhan == "Office":
            rekomendasi = "Lenovo IdeaPad Slim 3"
        elif kebutuhan == "Gaming":
            rekomendasi = "ASUS Vivobook Ryzen"
        elif kebutuhan == "Editing":
            rekomendasi = "HP 14s Ryzen 5"
        else:
            rekomendasi = "Acer Aspire Lite"

    elif budget == "5 - 10 Juta":
        if kebutuhan == "Office":
            rekomendasi = "ASUS Vivobook 14"
        elif kebutuhan == "Gaming":
            rekomendasi = "Acer Nitro 5"
        elif kebutuhan == "Editing":
            rekomendasi = "Lenovo LOQ"
        else:
            rekomendasi = "MacBook Air M1"

    else:
        if kebutuhan == "Office":
            rekomendasi = "Dell XPS 13"
        elif kebutuhan == "Gaming":
            rekomendasi = "ROG Strix G16"
        elif kebutuhan == "Editing":
            rekomendasi = "MacBook Pro M3"
        else:
            rekomendasi = "ThinkPad X1 Carbon"

    st.success("Rekomendasi Laptop Anda:")
    st.write(rekomendasi)