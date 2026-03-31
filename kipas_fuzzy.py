import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import matplotlib.pyplot as plt

suhu = ctrl.Antecedent(np.arange(0, 41, 1), 'suhu')
kelembapan = ctrl.Antecedent(np.arange(0, 101, 1), 'kelembapan')
kecepatan = ctrl.Consequent(np.arange(0, 101, 1), 'kecepatan')

suhu['dingin'] = fuzz.trimf(suhu.universe, [0, 0, 20])
suhu['normal'] = fuzz.trimf(suhu.universe, [15, 25, 35])
suhu['panas'] = fuzz.trimf(suhu.universe, [20, 40, 40])

kelembapan['kering'] = fuzz.trimf(kelembapan.universe, [0, 0, 50])
kelembapan['sedang'] = fuzz.trimf(kelembapan.universe, [30, 50, 70])
kelembapan['lembab'] = fuzz.trimf(kelembapan.universe, [50, 100, 100])

kecepatan['rendah'] = fuzz.trimf(kecepatan.universe, [0, 0, 50])
kecepatan['sedang'] = fuzz.trimf(kecepatan.universe, [25, 50, 75])
kecepatan['tinggi'] = fuzz.trimf(kecepatan.universe, [50, 100, 100])

rule1 = ctrl.Rule(suhu['dingin'] | kelembapan['kering'], kecepatan['rendah'])
rule2 = ctrl.Rule(suhu['normal'] & kelembapan['sedang'], kecepatan['sedang'])
rule3 = ctrl.Rule(suhu['panas'] & kelembapan['lembab'], kecepatan['tinggi'])

sistem = ctrl.ControlSystem([rule1, rule2, rule3])
simulasi = ctrl.ControlSystemSimulation(sistem)

suhu_input = 30
kelembapan_input = 70
simulasi.input['suhu'] = suhu_input
simulasi.input['kelembapan'] = kelembapan_input
simulasi.compute()

print(f"Kecepatan kipas: {simulasi.output['kecepatan']:.2f}")

suhu.view(sim=simulasi)
kelembapan.view(sim=simulasi)
kecepatan.view(sim=simulasi)
plt.show()