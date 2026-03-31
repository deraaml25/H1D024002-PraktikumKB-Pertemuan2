# Import library
import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import matplotlib.pyplot as plt

# Menyiapkan himpunan Fuzzy
suhu = ctrl.Antecedent(np.arange(0, 41, 1), 'suhu')
kelembapan = ctrl.Antecedent(np.arange(0, 101, 1), 'kelembapan')
kecepatan = ctrl.Consequent(np.arange(0, 101, 1), 'kecepatan')

# Suhu (0-40 derajat Celsius)
suhu['Dingin'] = fuzz.trimf(suhu.universe, [0, 0, 20])
suhu['Sedang'] = fuzz.trimf(suhu.universe, [10, 20, 30])
suhu['Panas']  = fuzz.trimf(suhu.universe, [25, 40, 40])

# Kelembapan (0-100 %)
kelembapan['Rendah']  = fuzz.trimf(kelembapan.universe, [0, 0, 50])
kelembapan['Sedang']  = fuzz.trimf(kelembapan.universe, [20, 50, 80])
kelembapan['Tinggi']  = fuzz.trimf(kelembapan.universe, [60, 100, 100])

# Kecepatan kipas (0-100)
kecepatan['Lambat']  = fuzz.trimf(kecepatan.universe, [0, 0, 50])
kecepatan['Sedang']  = fuzz.trimf(kecepatan.universe, [20, 50, 80])
kecepatan['Cepat']   = fuzz.trimf(kecepatan.universe, [60, 100, 100])

# Tampilkan grafik himpunan fuzzy
suhu.view()
kelembapan.view()
kecepatan.view()
input("Tekan ENTER untuk melanjutkan")

# Aturan Fuzzy (IF-THEN)
aturan1 = ctrl.Rule(suhu['Dingin'] & kelembapan['Rendah'],  kecepatan['Lambat'])
aturan2 = ctrl.Rule(suhu['Sedang'] | kelembapan['Sedang'],  kecepatan['Sedang'])
aturan3 = ctrl.Rule(suhu['Panas']  & kelembapan['Tinggi'],  kecepatan['Cepat'])
aturan4 = ctrl.Rule(suhu['Panas']  & kelembapan['Rendah'],  kecepatan['Sedang'])
aturan5 = ctrl.Rule(suhu['Dingin'] & kelembapan['Tinggi'],  kecepatan['Sedang'])

# Inference Engine dan Sistem Fuzzy
engine = ctrl.ControlSystem([aturan1, aturan2, aturan3, aturan4, aturan5])
system = ctrl.ControlSystemSimulation(engine)

# Pengujian
system.input['suhu'] = 32
system.input['kelembapan'] = 70
system.compute()

# Output dengan format yang diminta (TAMBAHAN)
print("=" * 50)
print("   SISTEM LOGIKA FUZZY - KIPAS ANGIN")
print("=" * 50)
print(f"Suhu Lingkungan      : 32 °C")
print(f"Kelembapan           : 70 %")
print("-" * 50)
print(f"Kecepatan Kipas      : {system.output['kecepatan']:.2f} %")
print("=" * 50)

kecepatan.view(sim=system)
input("Tekan ENTER untuk melanjutkan")