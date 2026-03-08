# 1. Adım: İçinde Python 3.9 olan hazır bir temel kutu al
FROM python:3.9-slim

# 2. Adım: Kutunun içinde 'app' adında bir çalışma klasörü aç
WORKDIR /app

# 3. Adım: Bilgisayarımızdaki dosyaları bu kutunun içine kopyala
COPY . .

# 4. Adım: Alışveriş listesindeki kütüphaneleri kutunun içine kur
RUN pip install -r requirements.txt

# 5. Adım: Kutunun dış dünyaya açılacağı kapıyı (port) belirle
EXPOSE 8501

# 6. Adım: Kutu çalıştığında otomatik olarak bu komutu yürüt
CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]