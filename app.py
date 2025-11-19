import streamlit as st

def urutkan_bilangan(a, b, c):
    """
    Mengurutkan tiga bilangan dari yang terkecil ke terbesar.
    Menggunakan fungsi bawaan 'sorted()' Python untuk efisiensi.
    """
    
    # Masukkan bilangan ke dalam list
    bilangan = [a, b, c]
    
    # Urutkan list
    bilangan_terurut = sorted(bilangan)
    
    # Mengembalikan hasil dalam bentuk string yang mudah dibaca
    return f"{bilangan_terurut[0]}, {bilangan_terurut[1]}, {bilangan_terurut[2]}"

# --- Bagian Utama Aplikasi Streamlit ---

st.title("🔢 Aplikasi Pengurutan Tiga Bilangan")
st.markdown("Masukkan tiga bilangan bulat di bawah ini.")

# Widget Input Bilangan Streamlit
# Menggunakan kolom untuk tata letak yang lebih rapi
col1, col2, col3 = st.columns(3)

with col1:
    a_input = st.number_input("Bilangan Pertama (a):", value=10, step=1, format="%d")

with col2:
    b_input = st.number_input("Bilangan Kedua (b):", value=5, step=1, format="%d")

with col3:
    c_input = st.number_input("Bilangan Ketiga (c):", value=20, step=1, format="%d")

st.markdown("---")

# Tombol untuk memicu perhitungan
if st.button("Urutkan Bilangan"):
    # Panggil fungsi pengurutan
    hasil_urutan = urutkan_bilangan(a_input, b_input, c_input)
    
    # Tampilkan hasil
    st.success(f"**Urutan bilangan dari yang paling kecil:** {hasil_urutan}")

# --- Alternatif (Menggunakan Logika Asli Anda) ---

# Jika Anda ingin tetap menggunakan logika if/elif/else yang Anda berikan:
st.subheader("💡 Hasil dengan Logika Pengurutan Asli Anda")

if st.button("Urutkan (Logika Asli)"):
    # Mengambil nilai saat ini dari input
    a, b, c = a_input, b_input, c_input
    hasil = ""

    if a == max(a,b,c):
        if b>c:
            hasil = f"Urutan bilangan dari yang paling kecil: {c}, {b}, {a}"
        else :
            hasil = f"Urutan bilangan dari yang paling kecil: {b}, {c}, {a}"
    elif b == max(a,b,c):
        if a>c:
            hasil = f"Urutan bilangan dari yang paling kecil: {c}, {a}, {b}"
        else :
            hasil = f"Urutan bilangan dari yang paling kecil: {a}, {c}, {b}"
    elif c == max(a,b,c):
        if a>b:
            hasil = f"Urutan bilangan dari yang paling kecil: {b}, {a}, {c}"
        else :
            hasil = f"Urutan bilangan dari yang paling kecil: {a}, {b}, {c}"
            
    st.info(hasil)