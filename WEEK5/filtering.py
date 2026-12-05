import pandas as pd
data = {"Meyve": ["Elma", "Muz", "Nar", "Üzüm", "Kivi"],
        "Fiyat": [30, 45, 55, 40, 50],
        "Stok Durumu": ["Stokta var", "Stokta var", "Tükendi", "Stokta var", "Tükendi"]}
df = pd.DataFrame(data)
print(f"\nMeyveler veri seti:\n\n{df}\n")
df_filtered = df[df["Fiyat"] > 40]
print(f"Fiyatı 40'tan fazla olan meyveler:\n\n{df_filtered}\n")
