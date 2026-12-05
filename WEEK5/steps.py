import numpy as np
import pandas as pd
stepsArray = np.array([8000, 12000, 6500, 10000, 15000, 4000, 9000])
print(f"Toplam adım sayısı: {np.sum(stepsArray)}")
print(f"Günlük adım ortalaması: {np.mean(stepsArray)}")
days = ["Pazartesi", "Salı", "Çarşamba", "Perşembe", "Cuma", "Cumartesi", "Pazar"]
df = pd.DataFrame({"Gün": days, "Adım Sayısı": stepsArray})
print(f"\nGünlük adım sayısı veri seti:\n\n{df}\n")
print(f"Günlük adım sayısı 10000'in üzerinde olan günler:\n\n{df[df['Adım Sayısı'] > 10000]}\n")
