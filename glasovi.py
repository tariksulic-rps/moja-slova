"""
Moja slova – pravi sve glasove aplikacije prirodnim AI glasom.

Pokreni u folderu aplikacije (gdje je index.html). Snimke se spremaju u folder "a"
i zamjenjuju robotski glas.

NAČIN 1 – Microsoft Vesna (besplatno, bez računa):
    pip install edge-tts
    python glasovi.py

NAČIN 2 – ElevenLabs (treba račun i API ključ):
    pip install requests
    python glasovi.py eleven TVOJ_API_KLJUC ID_GLASA
"""
import sys, os, asyncio

SLOVA = ["A","B","C","Č","Ć","D","Dž","Đ","E","F","G","H","I","J","K",
         "L","Lj","M","N","Nj","O","P","R","S","Š","T","U","V","Z","Ž"]
RIJECI = ("auto balon cvijet čarapa ćuk drvo džem đak ekran fudbal gljiva hljeb "
          "igračka jabuka kuća lav ljestve mačka nos njuška ovca pas riba sunce "
          "šešir torta uho voz zec žaba").split()

TEKSTOVI = {}
for i, (s, w) in enumerate(zip(SLOVA, RIJECI)):
    TEKSTOVI[f"k{i}"] = f"{s}... kao {w}."   # "A, kao auto"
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

os.makedirs("a", exist_ok=True)


async def edge():
    import edge_tts
    for ime, tekst in TEKSTOVI.items():
        await edge_tts.Communicate(tekst, "bs-BA-VesnaNeural", rate="-15%").save(f"a/{ime}.mp3")
        print("✓", ime, tekst)


def eleven(kljuc, glas):
    import requests
    for ime, tekst in TEKSTOVI.items():
        r = requests.post(
            f"https://api.elevenlabs.io/v1/text-to-speech/{glas}",
            headers={"xi-api-key": kljuc},
            json={"text": tekst, "model_id": "eleven_multilingual_v2",
                  "voice_settings": {"stability": 0.6, "similarity_boost": 0.8}},
        )
        r.raise_for_status()
        open(f"a/{ime}.mp3", "wb").write(r.content)
        print("✓", ime, tekst)


if len(sys.argv) >= 4 and sys.argv[1] == "eleven":
    eleven(sys.argv[2], sys.argv[3])
else:
    asyncio.run(edge())
print("Gotovo! Folder 'a' ima nove glasove.")
