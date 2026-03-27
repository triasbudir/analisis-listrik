import pandas as pd
import matplotlib.pyplot as plt

# Data simulasi konsumsi listrik rumah tangga (kWh per bulan)
data = {
    'Bulan': ['Jan', 'Feb', 'Mar', 'Apr', 'Mei', 'Jun',
              'Jul', 'Agu', 'Sep', 'Okt', 'Nov', 'Des'],
    'Konsumsi_kWh': [120, 115, 130, 125, 140, 155,
                     160, 158, 145, 135, 128, 150],
    'Biaya_Rupiah': [180000, 172500, 195000, 187500, 210000, 232500,
                     240000, 237000, 217500, 202500, 192000, 225000]
}

df = pd.DataFrame(data)

# Analisis dasar
print("=== ANALISIS KONSUMSI LISTRIK ===")
print(df)
print(f"\nRata-rata konsumsi: {df['Konsumsi_kWh'].mean():.1f} kWh/bulan")
print(f"Konsumsi tertinggi: {df['Konsumsi_kWh'].max()} kWh ({df.loc[df['Konsumsi_kWh'].idxmax(), 'Bulan']})")
print(f"Konsumsi terendah: {df['Konsumsi_kWh'].min()} kWh ({df.loc[df['Konsumsi_kWh'].idxmin(), 'Bulan']})")
print(f"Total biaya setahun: Rp {df['Biaya_Rupiah'].sum():,}")

# Buat grafik
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 8))

# Grafik konsumsi
ax1.bar(df['Bulan'], df['Konsumsi_kWh'], color='steelblue')
ax1.set_title('Konsumsi Listrik per Bulan (kWh)')
ax1.set_xlabel('Bulan')
ax1.set_ylabel('kWh')
ax1.axhline(y=df['Konsumsi_kWh'].mean(), color='red', linestyle='--', label='Rata-rata')
ax1.legend()

# Grafik biaya
ax2.plot(df['Bulan'], df['Biaya_Rupiah'], color='orange', marker='o', linewidth=2)
ax2.set_title('Biaya Listrik per Bulan (Rupiah)')
ax2.set_xlabel('Bulan')
ax2.set_ylabel('Rupiah')
ax2.fill_between(range(len(df['Bulan'])), df['Biaya_Rupiah'], alpha=0.3, color='orange')

plt.tight_layout()
plt.savefig('grafik_listrik.png')
print("\nGrafik tersimpan sebagai grafik_listrik.png")
