import numpy as np
grades = np.array([50, 75, 90, 60, 85])
print(f"""Sınıf ortalaması: {np.mean(grades)}
Sınıfın en yüksek notu: {np.max(grades)}
Sınıfın en düşük notu: {np.min(grades)}""")