import pandas as pd
import sqlite3
import matplotlib.pyplot as plt  # <-- Novi alat: Platno
import seaborn as sns            # <-- Novi alat: Umjetnik

# --- Priprema podataka ---
# Da bi ova vježba radila, trebamo 'igra.db'
# Preskočit ćemo stvaranje baze, ali zamislimo da smo povukli podatke
# i da imamo DataFrame 'df_igraci' koji izgleda ovako:
#    Snaga  Napad  X_mapa  Y_mapa  Level
# 0     10     25     100     200      5
# 1     12     30     110     210      7
# 2     50    100      50      80     25
# ... (i tako 1000 redaka)

# ZAMISLIMO DA SMO UPRAVO POKRENULI OVAJ KORAK:
# conn = sqlite3.connect('igra.db')
# df_igraci = pd.read_sql_query("SELECT * FROM statistike_igraca", conn)
# conn.close()
# (Mi ćemo preskočiti ovaj dio i samo definirati lažni df_igraci za potrebe vježbe)

# Kreiranje lažnih podataka za vježbu
data = {
    'Snaga': [10, 12, 15, 8, 20, 22, 25, 18, 40, 42, 45, 38],
    'Napad': [25, 30, 35, 20, 50, 55, 60, 45, 90, 95, 100, 85],
    'X_mapa': [10, 12, 15, 8, 200, 210, 205, 190, 50, 55, 48, 52],
    'Y_mapa': [20, 25, 30, 15, 300, 310, 290, 305, 80, 85, 75, 90],
    'Level': [1, 1, 2, 1, 15, 16, 15, 14, 30, 31, 29, 30]
}
df_igraci = pd.DataFrame(data)

print("--- Podaci za vježbu (statistike igrača): ---")
print(df_igraci.head())

# --- Graf 1: Korelacija (Snaga vs. Napad) ---
print("\nCrtam Graf 1 (Korelacija)...")
try:
    # 1. Kreiraj "platno" (figuru) određene veličine
    plt.figure(figsize=(10, 6))
    
    # 2. Reci "umjetniku" (Seaborn) da nacrta dijagram raspršenja
    sns.scatterplot(
        data=df_igraci,   # Koristi ove podatke
        x='Snaga',        # X-os je 'Snaga'
        y='Napad'         # Y-os je 'Napad'
    )
    
    # 3. Dodaj naslov i oznake (dobra praksa)
    plt.title('Odnos Snage i Napada u igri')
    plt.xlabel('Snaga lika (STR)')
    plt.ylabel('Moć napada (ATTACK)')
    plt.grid(True) # Dodaj mrežu
    
    # 4. Spremi graf kao sliku
    plt.savefig('vjezba_graf_1_korelacija.png')
    print("... Graf 1 spremljen kao 'vjezba_graf_1_korelacija.png'")

    # --- Graf 2: Mapa (Gdje su igrači visokog levela?) ---
    print("\nCrtam Graf 2 (Mapa levela)...")
    
    plt.figure(figsize=(10, 8))
    sns.scatterplot(
        data=df_igraci,
        x='X_mapa',       # X-os je koordinata na mapi
        y='Y_mapa',       # Y-os je koordinata na mapi
        hue='Level',      # <-- MATEMATIČKI TRIK: Boja (hue) je naša Z-os (Level)
        size='Level',     # <-- Dodatni trik: Neka i veličina točke ovisi o Z-osi
        palette='coolwarm' # Paleta boja (plavo-crveno)
    )
    plt.title('Mapa lokacija igrača po levelu')
    plt.xlabel('X koordinata')
    plt.ylabel('Y koordinata')
    plt.savefig('vjezba_graf_2_mapa.png')
    print("... Graf 2 spremljen kao 'vjezba_graf_2_mapa.png'")

except Exception as e:
    print(f"Dogodila se greška pri crtanju: {e}")

