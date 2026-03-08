import streamlit as st
from PIL import Image  # Fotoğrafları işlemek için kullanılan kütüphane
import io             # Fotoğrafı hafızada tutmak (geçici depo) için

# Başlık ve açıklama ekleyelim
st.title("📸 Oytun'un Fotoğraf Küçültücü Uygulaması")
st.write("Bilgisayar Mühendisliği projemizin ilk aşaması: Fotoğraf işleme.")

# 1. KISIM: Fotoğraf Yükleme Butonu
dosya = st.file_uploader("Lütfen bir fotoğraf seçin...", type=["jpg", "png", "jpeg"])

# Eğer kullanıcı bir dosya yüklediyse bu blok çalışır
if dosya is not None:
    # Fotoğrafı açalım
    resim = Image.open(dosya)
    
    # Orijinal resmi gösterelim
    st.subheader("Orijinal Fotoğraf")
    st.image(resim, caption="Yüklediğin fotoğraf", use_container_width=True)
    
    # 2. KISIM: Boyutlandırma İşlemi (Genişliği 400 piksel yapalım)
    genislik = 400
    w_orani = (genislik / float(resim.size[0]))
    yukseklik = int((float(resim.size[1]) * float(w_orani)))
    
    # 'resized_resim' adında küçük bir kopya oluşturuyoruz
    resized_resim = resim.resize((genislik, yukseklik), Image.Resampling.LANCZOS)
    
    # 3. KISIM: İşlenmiş hali göster
    st.subheader("İşlenmiş (Küçültülmüş) Fotoğraf")
    st.image(resized_resim, caption="400px genişliğinde yeni hali")
    
    # Başarı mesajı
    st.success(f"İşlem başarılı! Yeni boyutlar: {genislik}x{yukseklik}")