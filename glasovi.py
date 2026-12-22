"""
Moja slova – pravi sve glasove aplikacije prirodnim AI glasom.

Pokreni u folderu aplikacije (gdje je index.html). Snimke se spremaju u folder "a"
i zamjenjuju robotski glas.

NAČIN 1 – Microsoft Vesna (besplatno, bez računa):
    pip install edge-tts
    python glasovi.py

NAČIN 2 – ElevenLabs (treba račun, API ključ i ID glasa):
    pip install requests
    python glasovi.py eleven TVOJ_API_KLJUC ID_GLASA
    (opcionalno model na kraju, npr. eleven_multilingual_v2; zadano je eleven_v3 koji podržava bosanski)
    Samo novi glasovi iz verzije 6.1:  python glasovi.py eleven KLJUC ID_GLASA eleven_v3 nove
"""
import sys, os, asyncio

SLOVA = ["A","B","C","Č","Ć","D","Dž","Đ","E","F","G","H","I","J","K","L","Lj","M","N","Nj","O","P","R","S","Š","T","U","V","Z","Ž"]
RIJECI = ("auto balon cvijet čarapa ćuk drvo džem đak ekran fudbal gljiva hljeb "
          "igračka jabuka kuća lav ljestve mačka nos njuška ovca pas riba sunce "
          "šešir torta uho voz zec žaba").split()

TEKSTOVI = {}
for i, (s, w) in enumerate(zip(SLOVA, RIJECI)):
    TEKSTOVI[f"k{i}"] = f"{s} kao {w}."   # "A, kao auto"
    TEKSTOVI[f"w{i}"] = f"{w}."              # samo riječ
    TEKSTOVI[f"l{i}"] = f"{s}."              # samo slovo
TEKSTOVI.update({
    "q1": "Kojim slovom počinje?",
    "q2": "Pronađi isto slovo!",
    "q3": "Prati slovo prstom.",
    "p0": "Bravo!", "p1": "Super!", "p2": "Odlično!", "p3": "Tačno!",
    "no": "Pokušaj ponovo.",
    "q4": "Koja slika počinje ovim slovom?",
    "win": "Cilj! Bravo, pobjeda!",
    "roll": "Baci kocku!",
    "q5": "Pronađi balon sa slovom",
    "q6": "Koliko ih ima?",
    "miss": "Ovaj put ne. Probaj u sljedećem krugu!",
    "star": "Zvjezdica! Dva polja naprijed!",
    "f0": "Pronađi crvenu boju!", "f1": "Pronađi plavu boju!", "f2": "Pronađi zelenu boju!",
    "f3": "Pronađi žutu boju!", "f4": "Pronađi narandžastu boju!", "f5": "Pronađi ljubičastu boju!",
    "q7": "Napiši slovo",
    "q8": "Nahrani me! Daj mi nešto što počinje slovom",
    "yum": "Njam, njam! Hvala!",
    "yuck": "Bljak! To ne počinje tim slovom.",
    "mem": "Pronađi parove: slovo i sliku!",
    "hi": "Zdravo! Hajde da se igramo slovima!",
    "sleep": "Vrijeme je za odmor. Vidimo se kasnije!",
    "n1": "Jedan!", "n2": "Dva!", "n3": "Tri!", "n4": "Četiri!", "n5": "Pet!", "n6": "Šest!",
})

# Verzija 6.1: nova uputstva i riječi s ostrva. Sve nove (6.1 + 6.4): python glasovi.py eleven KLJUC GLAS [model] nove
NOVI = {
    "q9": "Koje slovo čuješ?",
    "q10": "Pronađi sva ova slova!",
    "q11": "Pronađi parove: veliko i malo slovo!",
    "q12": "Pronađi malo slovo!",
    "q13": "Pronađi veliko slovo!",
    "q14": "Napiši ovo slovo bez pomoći. Imaš tri pokušaja.",
    "q15": "Dodirni slova jedno po jedno.",
    "q16": "Složi riječ!",
    "q17": "Koja riječ ide uz sliku?",
    "q18": "Stigli smo do dvorca! Pokaži šta znaš.",
    "q19": "Završni ispit! Pokaži sva slova koja znaš.",
    "o1": "Ostrvo je završeno! Bravo!",
    "o2": "Most je spušten! Idemo dalje!",
    "o3": "Ispit je položen! Sva slova su tvoja!",
    "o4": "Skoro! Još malo vježbe, pa probaj ponovo.",
    "o5": "Novo ostrvo te čeka sutra!",
    "o6": "Iznenađenje! Dodirni poklon!",
    "o7": "Novi stiker!",
    "o8": "Nova kartica za tvoju kolekciju!",
    "o9": "Dnevni poklon! Bravo što učiš svaki dan!",
    "o10": "Riječ je pročitana! Bravo!",
    "o11": "Zlatna kartica! Znaš i malo slovo!",
    "o12": "Otvoren je novi paket stikera!",
    "o13": "Paket je pun! Novi pehar!",
    "r0": "mama.",
    "r1": "babo.",
    "r2": "nena.",
    "r3": "Alma.",
    "r4": "dedo.",
    "r5": "beba.",
}
# Verzija 6.4: slogovi (ma, me, mi…) i nova uputstva.
# Ime fajla: y<indeks suglasnika>_<samoglasnik 0-4 = a e i o u>, npr. y17_0 = "ma".
SLOVA = ["A","B","C","Č","Ć","D","Dž","Đ","E","F","G","H","I","J","K","L","Lj","M","N","Nj","O","P","R","S","Š","T","U","V","Z","Ž"]
SAMO = [0, 8, 12, 20, 26]  # A E I O U
SLOGOVI = {f"y{c}_{v}": (SLOVA[c] + SLOVA[s]).lower() + "."
           for c in range(len(SLOVA)) if c not in SAMO for v, s in enumerate(SAMO)}
SLOGOVI.update({
    "q20": "Spoji glasove i pročitaj slog!",
    "q21": "Koji slog čuješ?",
    "q22": "Složi riječ od slogova!",
    "q23": "Složi slog koji čuješ!",
    "o14": "Bravo! Znaš nove slogove!",
})
# "nove" pravi sve što još nedostaje: uputstva 6.1 i slogove 6.4.
NOVI.update(SLOGOVI)
TEKSTOVI.update(NOVI)

os.makedirs("a", exist_ok=True)


async def edge():
    import edge_tts
    for ime, tekst in TEKSTOVI.items():
        await edge_tts.Communicate(tekst, "bs-BA-VesnaNeural", rate="-15%").save(f"a/{ime}.mp3")
        print("✓", ime, tekst)


def eleven(kljuc, glas, model="eleven_v3", samo=None):
    import requests, time
    url = f"https://api.elevenlabs.io/v1/text-to-speech/{glas}?output_format=mp3_44100_128"
    jezik = True
    for ime, tekst in (samo or TEKSTOVI).items():
        for pokusaj in range(3):
            body = {"text": tekst, "model_id": model,
                    "voice_settings": {"stability": 0.5, "similarity_boost": 0.8}}
            if jezik:
                body["language_code"] = "bs"
            r = requests.post(url, headers={"xi-api-key": kljuc}, json=body, timeout=60)
            if r.status_code in (400, 422) and jezik and "language" in r.text.lower():
                jezik = False          # model ne prima language_code: pokušaj bez njega
                continue
            if r.status_code == 429:
                time.sleep(3); continue
            break
        if r.status_code == 401:
            sys.exit("Greška: API ključ nije ispravan ili nema dozvolu za Text to Speech.")
        if r.status_code == 404:
            sys.exit("Greška: ID glasa nije pronađen. Dodajte glas u My Voices i kopirajte njegov Voice ID.")
        if not r.ok:
            sys.exit(f"Greška {r.status_code}: {r.text[:300]}")
        open(f"a/{ime}.mp3", "wb").write(r.content)
        print("✓", ime, tekst)


# Verzija 6.6: čitanje (rečenice, priče, pitanja, riječi) je u citanje.json pored ove skripte.
# Samo te: python glasovi.py eleven KLJUC GLAS [model] citanje
if len(sys.argv) >= 4 and sys.argv[1] == "eleven":
    import json
    args = [a for a in sys.argv[4:] if a not in ("nove", "citanje")]
    samo = None
    if "nove" in sys.argv[4:]:
        samo = NOVI
    if "citanje" in sys.argv[4:]:
        samo = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "citanje.json"), encoding="utf-8"))
    eleven(sys.argv[2], sys.argv[3], *(args[:1]), samo=samo)
else:
    asyncio.run(edge())
print("Gotovo! Folder 'a' ima nove glasove.")
