"""
Projekt 1: Personlig citatbank
Ett menybaserat program för att hantera citat med filhantering.
"""

import random
import json

def ladda_citat_fran_fil(filnamn):
    try:
        with open(filnamn, "r", encoding="utf8") as f:
         data = json.load(f)
        return data
    except (FileNotFoundError, json.JSONDecodeError):
        return []
    """
    Laddar citat från en textfil.
    
    Parametrar:
        filnamn (str): Namnet på filen att läsa från
    
    Returnerar:
        list: En lista med alla citat (varje rad är ett citat)
              Returnerar tom lista om filen inte finns.
    """


def spara_citat_till_fil(citatlista, filnamn):
    with open(filnamn, "w", encoding="utf8") as f:
        json.dump(citatlista, f, ensure_ascii=False, indent=4)


def visa_alla_citat(citatlista):
    print("hej")

    if not citatlista:
        print("\nListan är tom!")
    else:
        print("\n--- Dina Citat ---")
        for i, c in enumerate(citatlista, 1):
            print(f"{i}. \"{c['text']}\" - {c['forfattare']}")
    """
    Skriver ut alla citat med numrering.
    
    Parametrar:
        citatlista (list): Listan med citat som ska visas
    """
    # : Implementera funktionen
    # Tips: Använd enumerate() för att få index
    # Tips: Använd strip() för att ta bort radbrytningar
   


def lagg_till_citat(citatlista):
    text = input("Skriv citatet: ")
    forfattare = input("Vem är författaren?: ")
    nytt_objekt = {"text": text, "forfattare": forfattare}
    citatlista.append(nytt_objekt)
    return True
    """
    Lägger till ett nytt citat i listan.
    Användaren får mata in citat och författare.
    
    Parametrar:
        citatlista (list): Listan som citatet ska läggas till i
    
    Returnerar:
        bool: True om citatet lades till, False annars
    """
    # : Implementera funktionen
    # Tips: Använd input() för att fråga efter citat och författare
    # Tips: Formatet bör vara "Citatet - Författare"
 

def slumpa_citat(citatlista):
    if not citatlista:
        print("Inga citat sparade.")
    else:
        val_citat = random.choice(citatlista)
        print(f"\nSlumpat: \"{val_citat['text']}\" - {val_citat['forfattare']}")
    """
    Visar ett slumpmässigt citat från listan.
    
    Parametrar:
        citatlista (list): Listan att välja citat från
    """
    # : Implementera funktionen
    # Tips: Använd random.randint() eller random.choice()
    # Tips: Kontrollera att listan inte är tom först
    

def ta_bort_citat(citatlista):
    visa_alla_citat(citatlista)
    if not citatlista: return False
    try:
        val = int(input("\nVilket nummer vill du ska försvinna: "))
        if 1 <= val <= len(citatlista):
            citatlista.pop(val - 1)
            print("Citatet är eliminerat.")
            return True
    except ValueError:
        print("Ange en siffra.")
    return False

def redigera_citat(citatlista):
    visa_alla_citat(citatlista)
    if not citatlista: return False
    try:
        val = int(input("\nVilket nummer vill du ändra?: "))
        if 1 <= val <= len(citatlista):
            index = val - 1
            ny_text = input("Ny text (lämna tom för att behålla): ")
            if ny_text:
                citatlista[index]['text'] = ny_text
            return True
    except ValueError:
        print("Ange en siffra.")
    return False

def huvudprogram():
    
    kategori = "Allmänt"
    filnamn = f"{kategori}.json" 
    citat = ladda_citat_fran_fil(filnamn)

    while True:
        
        print(f"\n--- MENY: Kategori {kategori}) ---")
        print("1. Visa alla citat")
        print("2. Lägg till nytt")
        print("3. Slumpa citat")
        print("4. Ta bort citat")
        print("5. Redigera citat")
        print("6. Sök efter citat")
        print("7. Visa statistik")
        print("8. Byt kategori")        
        print("9. Exportera till HTML") 
        print("10. Avsluta")
        
        val = input("\nVälj en siffra ")

       
        if val == "1":
            visa_alla_citat(citat)
        elif val == "2":
            if lagg_till_citat(citat):
                spara_citat_till_fil(citat, filnamn)
        elif val == "3":
            slumpa_citat(citat)
        elif val == "4":
            if ta_bort_citat(citat):
                spara_citat_till_fil(citat, filnamn)
        elif val == "5":
            if redigera_citat(citat):
                spara_citat_till_fil(citat, filnamn)
        elif val == "6":
            sok_citat(citat)
        elif val == "7":
            visa_statistik(citat)
            
        elif val == "8":
            kategori = input("Vilken kategori vill du öppna? ").lower()
            filnamn = f"{kategori}.json"
            citat = ladda_citat_fran_fil(filnamn)
            print(f"Du har växlat till kategorin: {kategori}")

        elif val == "9":
            exp_fil = exportera_till_html(citat, kategori)

        elif val == "10":
            print("Programmet avslutas. Adios!")
            break
        else:
            print("Felaktigt val, försök igen.")

    

def sok_citat(citatlista):

    sokstrang = input("Ange nyckelord: ").lower()
    traffar = []
    
    for c in citatlista:
        if sokstrang in c['text'].lower() or sokstrang in c['forfattare'].lower():
            traffar.append(c)
    
    if traffar:
        print(f"\n--- Hittade {len(traffar)} citat ---")
        for i, c in enumerate(traffar, 1):
            print(f"{i}. \"{c['text']}\" - {c['forfattare']}")
    else:
        print("\nInga citat hittade.")

def visa_statistik(citatlista):
    if not citatlista:
        print("\nIngen statistik tillgänglig (listan är tom).")
        return

    antal = len(citatlista)
    
    langsta = citatlista[0]
    kortaste = citatlista[0]

    for c in citatlista:
        if len(c['text']) > len(langsta['text']):
            langsta = c
        if len(c['text']) < len(kortaste['text']):
            kortaste = c

    print("\n--- Statistik ---")
    print(f"Antal citat: {antal}")
    print(f"Längsta citatet ({len(langsta['text'])} tecken): \"{langsta['text']}\"")
    print(f"Kortaste citatet ({len(kortaste['text'])} tecken): \"{kortaste['text']}\"")

def exportera_till_html(citatlista, kategori):
     filnamn = f"mina_citat_{kategori}.html"
     with open(filnamn, "w", encoding="utf8") as f:
        f.write(f"<html><head><title>Citat: {kategori}</title></head>")
        f.write("<body style='font-family: Arial; padding: 20px; background-color: #f0f0f0;'>")
        f.write(f"<h1 style='color: #333;'>Mina {kategori}-citat</h1><ul>")
        
        for c in citatlista:
            f.write(f"<li style='background: white; margin: 10px; padding: 15px; border-radius: 5px; list-style: none; box-shadow: 2px 2px 5px #ccc;'>")
            f.write(f"<b>\"{c['text']}\"</b><br>— {c['forfattare']}</li>")
            
        f.write("</ul></body></html>")
     print(f"Citaten har exporterats till {filnamn}!")

if __name__ == "__main__":
    huvudprogram()