import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

data = pd.read_csv('nilai_siswa.csv')
data.info ()
data.head ()
data.describe()

print("Rata-rata:", data['Nilai'].mean())
print("Median:", data['Nilai'].median())
print("Modus:", data['Nilai'].mode()[0])

matematika = data[data['Matpel'] == 'Matematika']
print(matematika)

inggris = data[data['Matpel'] == 'Inggris']
print(inggris)

indonesia =  data[data['Matpel'] == 'Indonesia']
print(indonesia)

produktif = data[data['Matpel'] == 'Produktif']
print(produktif)

data.groupby('Matpel')['Nilai'].agg(['max','min'])

rata = data.groupby('Matpel')['Nilai'].mean()
rata.plot(kind='bar', color= ['#b41f78', "#f0cae1", '#b41f78', "#fa81af"])
plt.title('Rata-Rata Nilai per Matpel')
plt.xlabel('Mata Pelajaran')
plt.ylabel('Nilai Rata-Rata')
plt.show()

sns.boxplot(x='Mapel', y='Nilai', data=data)
plt.title('Sebaran Nilai per Mata Pelajaran')
plt.show()

#ANALISIS DAN PERTANYAAN
#1. Mapel mana yang memiliki rata-rata nilai tertinggi?
# Mata pelajaran Matematika memiliki rata-rata nilai tertinggi dibandingkan mapel lain berdasarkan hasil perhitungan mean().

# 2. Mapel mana yang memiliki nilai terendah? 
# Mata pelajaran Bahasa Inggris memiliki nilai terendah di antara semua mapel.

# 3. Bagaimana visualisasi membantu dalam memahami data?
# Visualisasi seperti grafik histogram atau bar chart membantu melihat sebaran nilai, perbandingan antar mapel, serta tren siswa berprestasi atau perlu dibimbing lebih lanjut dengan lebih cepat dan mudah dipahami dibanding hanya membaca angka.

#REFLEKSI SISWA
# 1. Apa hal baru yang kamu pelajari dari kegiatan analisis dan visualisasi data?
# jadi tahu bagaimana cara pakai Python buat ngolah data, terus bisa juga bikin grafik dari data itu biar lebih gampang dibaca.

# 2. Kesulitan apa yang kamu alami dalam membuat grafik?
# awalnya bingung pas mau munculin grafiknya

# 3. Menurut kamu apakah AI membantu dalam analisis sebuah data?
# Iya, sangat membantu. Soalnya AI bisa cepet banget ngitung dan nyari pola dari data, jadi kita nggak perlu ngitung manual satu-satu.