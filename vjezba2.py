import pandas as pd
import sqlite3 as sq
podaci = {
    'Igrac': ['Aragorn', 'Legolas', 'Gimli', 'Gandalf'],
    'Bodovi': [9500, 8900, 7200, 15000]
}
df_scores = pd.DataFrame(podaci)

print("--- Ovo su naši podaci (iz Pandasa): ---")
print(df_scores)
print("\nSada ih spremamo u trajnu bazu podataka...")
DB_IME = 'dvorana_slavnih.db'  # Ime datoteke baze
TABLICA_IME = 'najbolji_rezultati' 
try:
    conn = sq.connect(DB_IME)
 
 # 3. NAJVAŽNIJA NAREDBA: Pandas .to_sql()
    # "Hej, DataFrame (df_scores), prebaci se u SQL (to_sql)!"
    df_scores.to_sql(
        TABLICA_IME,    # Kako da se zove tablica u bazi?
        conn,           # Koju konekciju (vezu) da koristimo?
        
        # Ovo je važno: Što ako tablica 'najbolji_rezultati' već postoji?
        # 'replace' = Obriši staru i stavi ovu novu (dobro za testiranje)
        # 'append' = Dodaj ove podatke na kraj postojeće (korisno kasnije)
        if_exists='replace',
        
        # Još jedna važna stvar: Ne želimo spremiti Pandasov interni
        # index (one brojeve 0, 1, 2...) kao stvarni stupac u bazi.
        index=False
    )
      # 4. Potvrdi promjene (kao 'Save' u Wordu)
    conn.commit()
    
    # 5. Prekini vezu (spusti slušalicu)
    conn.close()
    
    print(f"\nUspjeh! Rezultati su trajno spremljeni u '{DB_IME}'.")
    print(f"Provjeri folder, trebala bi se pojaviti nova datoteka!")

except Exception as e:
    print(f"Dogodila se greška prilikom spremanja u bazu: {e}")

