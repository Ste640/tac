# Règles v3 (fenêtre locale ±130 car. autour de chaque occurrence). Mises au point sur les 75 pages annotées : estimation optimiste.
import re, pandas as pd
I=re.I
CINEMA=re.compile(r"enf\.? non adm|enfants? non adm|\bp\.?\s?f\.?\b|\bena\b|perm\.|permanent|V\.O\.|ELDORADO|ALBERT HALL|ACROPOLE|cin[ée]ma|\bfilms?\b|\bcine\b|FORUM|AMBASSADOR|GALERIES|CAPITOLE|BEAUX-ARTS|ECRAN|Heiberg|Helberg|Negulesco|Stanwyck|Clifton",I)
COURSES=re.compile(r"pesage|pelouse|non plac|mutuel|jumel|steeple|poulain|cheval|chevaux|jockey|hippodrome|\b\d{1,2}/1\b|\([A-Z][a-zé]+\)\s*[;:,]|prix\b",I)
RADIO=re.compile(r"\d{1,2}[-.h]\d{2}\s*:|radioph|sottens|émission|T\.S\.F|Hilversum|Daventry|Droitwich|B\.B\.C|R\.T\.B|R\.T\.F|télévision|th[ée][aâ]tre",I)
COMMERCE=re.compile(r"\bpens\.|\bpension|biscuit|mélange|\bkg\b|app\. garnis|meublé|coq[- ]sur|villa|[àa] louer|vue s\. mer|digue|télépb|téléph",I)
EVOC=re.compile(r"naufrag|catastrophe|iceberg|survivant|rescap|victimes|sombr|coul[ée]|S\.O\.S|Ismay|Astor|Carpathia|Californian|disparu|noy[ée]s?|White[- ]Star|Olympic|paquebot|transatlantique|enqu[êe]te|périt|souvenant|légende|1912|Stead|Sancy|perte du|dernier voyage|premier voyage|mort sur",I)
def windows(t,n=130):
    return [re.sub(r"\s+"," ",t[max(0,m.start()-n):m.end()+n+6]) for m in re.finditer(r"<kw>",t)] or [t[:2*n]]
def classify3(date,t):
    w=windows(t); s=" ".join(w)
    if date<=pd.Timestamp("1912-04-14"):
        return "navire_avant_naufrage"
    if date<=pd.Timestamp("1912-05-31"): return "naufrage_a_chaud"
    if COURSES.search(s) and not re.search(r"naufrag|catastrophe|iceberg",s,I): return "courses"
    if COMMERCE.search(s) and not re.search(r"naufrag|catastrophe",s,I): return "commerce_hotel"
    if CINEMA.search(s) and not re.search(r"naufrag|catastrophe|1912",s,I): return "cinema"
    if RADIO.search(s) and not re.search(r"naufrag|catastrophe|1912",s,I): return "radio_tv"
    if EVOC.search(s): return "evocation_naufrage"
    return "autre"
