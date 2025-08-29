import streamlit as st

st.title("Aplikasi Serbaguna dengan Streamlit")

# --- Fitur 1: Kalkulator Sederhana ---
st.header("🧮 Kalkulator Sederhana")
num1 = st.number_input("Masukkan angka pertama", value=0.0)
num2 = st.number_input("Masukkan angka kedua", value=0.0)
operator = st.selectbox("Pilih operator", ["+", "-", "*", "/"])

if st.button("Hitung"):
    if operator == "+":
        result = num1 + num2
    elif operator == "-":
        result = num1 - num2
    elif operator == "*":
        result = num1 * num2
    elif operator == "/":
        result = num1 / num2 if num2 != 0 else "Tak terdefinisi (bagi 0)"
    st.success(f"Hasil: {result}")

# --- Fitur 2: Konversi Suhu ---
st.header("🌡️ Konversi Suhu")
input_temp = st.number_input("Masukkan nilai suhu", value=0.0)
input_unit = st.selectbox("Dari satuan", ["Celcius", "Reamur", "Fahrenheit"])
output_unit = st.selectbox("Ke satuan", ["Celcius", "Reamur", "Fahrenheit"])

def convert_temperature(value, from_unit, to_unit):
    # Konversi ke Celcius dulu
    if from_unit == "Reamur":
        value = value * 5/4
    elif from_unit == "Fahrenheit":
        value = (value - 32) * 5/9

    # Konversi dari Celcius ke target
    if to_unit == "Reamur":
        return value * 4/5
    elif to_unit == "Fahrenheit":
        return value * 9/5 + 32
    else:
        return value

if st.button("Konversi"):
    converted = convert_temperature(input_temp, input_unit, output_unit)
    st.success(f"Hasil konversi: {converted:.2f} {output_unit}")

# --- Fitur 3: Deret Fibonacci ---
st.header("🔢 Deret Fibonacci")
n = st.number_input("Masukkan jumlah bilangan", min_value=1, step=1)

def fibonacci(n):
    fib = [0, 1]
    for i in range(2, int(n)):
        fib.append(fib[-1] + fib[-2])
    return fib[:int(n)]

if st.button("Tampilkan Deret"):
    fib_sequence = fibonacci(n)
    st.success(f"Deret Fibonacci: {fib_sequence}")