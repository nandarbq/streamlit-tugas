import streamlit as st

# Judul
st.title("Aplikasi Streamlit: Kalkulator, Konversi Suhu, dan Deret Fibonacci")

# Menu
menu = st.sidebar.selectbox("Pilih Fitur", ["Kalkulator", "Konversi Suhu", "Deret Fibonacci"])

# Kalkulator
if menu == "Kalkulator":
    st.header("Kalkulator Sederhana")
    a = st.number_input("Masukkan angka pertama:", value=0.0)
    b = st.number_input("Masukkan angka kedua:", value=0.0)
    operator = st.selectbox("Pilih operator:", ["+", "-", "*", "/"])

    if st.button("Hitung"):
        if operator == "+":
            hasil = a + b
        elif operator == "-":
            hasil = a - b
        elif operator == "*":
            hasil = a * b
        elif operator == "/":
            hasil = a / b if b != 0 else "Tidak bisa dibagi 0"
        st.success(f"Hasil: {hasil}")

# Suhu
elif menu == "Konversi Suhu":
    st.header("Konversi Suhu")
    suhu = st.number_input("Masukkan nilai suhu:", value=0.0)
    satuan_asal = st.selectbox("Dari satuan:", ["Celcius", "Reamur", "Fahrenheit"])
    satuan_tujuan = st.selectbox("Ke satuan:", ["Celcius", "Reamur", "Fahrenheit"])

    def konversi_suhu(nilai, asal, tujuan):
        # Konversi ke Celcius
        if asal == "Celcius":
            c = nilai
        elif asal == "Reamur":
            c = nilai * 5/4
        elif asal == "Fahrenheit":
            c = (nilai - 32) * 5/9

        # Celcius ke tujuan
        if tujuan == "Celcius":
            return c
        elif tujuan == "Reamur":
            return c * 4/5
        elif tujuan == "Fahrenheit":
            return (c * 9/5) + 32

    if st.button("Konversi"):
        hasil = konversi_suhu(suhu, satuan_asal, satuan_tujuan)
        st.success(f"Hasil konversi: {hasil} {satuan_tujuan}")

# Fibonacci
elif menu == "Deret Fibonacci":
    st.header("Deret Fibonacci")
    n = st.number_input("Masukkan jumlah elemen (n):", min_value=1, step=1, value=5)

    def fibonacci(n):
        deret = [0, 1]
        while len(deret) < n:
            deret.append(deret[-1] + deret[-2])
        return deret[:n]

    if st.button("Generate"):
        st.success(f"Deret Fibonacci hingga {n} elemen: {fibonacci(n)}")
