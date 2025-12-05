import pandas as pd
import sqlite3 as sq
import matplotlib.pyplot as plt
import seaborn as sns           

mars_dokument = "mars_data.csv"
mars_df = pd.DataFrame() 

# --- FAZA 1: Čitanje i provjera podataka ---
try:
   
    mars_df = pd.read_csv(mars_dokument, sep=";", decimal=",")
    print("\n--- Prvih 5 redaka (Mars Data): ---")
    print(mars_df.head())
    print("\n--- Tehnički info (Mars Data): ---")
    
   
    mars_df.info()
    
except FileNotFoundError:
    print(f"\nUps! Datoteka '{mars_dokument}' nije pronađena.")
    print("file nije pronađen.")
    
except Exception as e:
    print(f"Dogodila se neočekivana greška prilikom čitanja datoteke: {e}")
# --- FAZA 2: Spremanje podataka u SQLite bazu podataka ---
DB_IME = 'mars_mission.db'
TABLICA_IME = 'rover_data'
if not mars_df.empty: 
    try:
        conn = sq.connect(DB_IME)
        mars_df.to_sql(
        TABLICA_IME,          
        conn,                
        if_exists='replace',  
        index=False
        )
        conn.commit()
        conn.close()
        print(f"\n[USPJEH FAZA 2] Podaci su trajno arhivirani!")
        print(f"Datoteka '{DB_IME}' je uspješno kreirana (ili ažurirana).")
    except Exception as e:
        print(f"\n[GREŠKA] Dogodila se greška prilikom spremanja u bazu: {e}")      
else:
    print("\n[INFO] Nije moguće nastaviti na spremanje u bazu jer DataFrame nije učitan (Faza 1 nije uspjela).")
#faza 3: Postavljam znanstvena pitanja 
try:
    # 1. Spajanje na bazu
    conn = sq.connect(DB_IME)

    # --- Izazov 1 (Pitanje Q1: Opći prosjeci) ---
    print("\n--- Q1: Prosječna Temperatura i Vlažnost u cijeloj misiji ---")
    Q1_UPIT = f"""
    SELECT 
        AVG(Temperatura_C) AS Prosjecna_Temperatura_C, 
        AVG(Vlaznost_Tla) AS Prosjecna_Vlaznost_Tla
    FROM 
        {TABLICA_IME};
    """
    q1_rezultat = pd.read_sql_query(Q1_UPIT, conn)
    print(q1_rezultat)

    # --- Izazov 2 (Pitanje Q2: Specifična kemija) ---
    print("\n--- Q2: Prosječna pH vrijednost kod visoke detekcije Metana (> 5.0 ppm) ---")
    Q2_UPIT = f"""
    SELECT 
        AVG(pH_Vrijednost) AS Prosjecni_pH_Visok_Metan
    FROM 
        {TABLICA_IME}
    WHERE 
        Detekcija_Metana_ppm > 5.0;
    """
    q2_rezultat = pd.read_sql_query(Q2_UPIT, conn)
    print(q2_rezultat)

    # --- Izazov 3 (Pitanje Q3: Top 10 lokacija) ---
    print("\n--- Q3: Top 10 najtoplijih lokacija (Koordinate i Temperatura) ---")
    Q3_UPIT = f"""
    SELECT 
        GPS_Lat, 
        GPS_Lon, 
        Temperatura_C
    FROM 
        {TABLICA_IME}
    ORDER BY 
        Temperatura_C DESC
    LIMIT 10;
    """
    q3_rezultat = pd.read_sql_query(Q3_UPIT, conn)
    print(q3_rezultat)
    
    # 4. Zatvaranje konekcije
    conn.close()
    print("\n[USPJEH FAZA 3] Sva znanstvena pitanja su uspješno obrađena i konekcija je zatvorena.")

except sq.Error as e:
    print(f"\n[GREŠKA FAZA 3] Dogodila se SQLite greška: {e}")
except Exception as e:
    print(f"\n[GREŠKA FAZA 3] Dogodila se neočekivana greška u Fazi 3: {e}")
#faza 4: vizualizacija podataka

conn = sq.connect("mars_mission.db")
df_svi_podaci = pd.read_sql_query(f"SELECT * FROM {TABLICA_IME}",conn)
conn.close()  
print("\n--- Podaci za vizualizaciju (Mars Data): ---")
print(df_svi_podaci.head())
# --- Graf 1: Korelacija (Snaga vs. Napad) ---
print("\nCrtam Graf 1 (Korelacija)...")
try:
    plt.figure(figsize=(10, 6))
    sns.scatterplot(
        data=df_svi_podaci,
        x="Temperatura_C",
        y="Vlaznost_Tla"
    )
    plt.title('Odnos temperature i vlaznosti tla na marsu')
    plt.xlabel("Temperatura_C")
    plt.ylabel("Vlaznost_Tla")
    plt.grid(True) 
    plt.savefig("graf_1_korelacija.png")
    print("... Graf 1 spremljen kao graf_1_korelacija.png")
# --- Graf 2: mapa (gdje su najtoplije lokacije?)
    print("\nCrtam Graf 2 (Mapa levela)...")
    
    plt.figure(figsize=(12, 8))
    sns.scatterplot(
        data=df_svi_podaci,
        x='GPS_Lon',     
        y='GPS_Lat',      
        hue='Detekcija_Metana_ppm',     
        size='Detekcija_Metana_ppm',     
        palette='Reds' 
    )
    plt.title('Mapa koncentracije metana (PPM)')
    plt.xlabel('GPS_Lon')
    plt.ylabel('GPS_Lat')
    plt.savefig('graf_2_mapa_metana.png')
    print("... Graf 2 spremljen kao 'graf_2_mapa_metana.png'")

except Exception as e:
    print(f"Dogodila se greška pri crtanju: {e}")


