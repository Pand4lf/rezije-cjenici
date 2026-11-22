# Režije – provjereni cjenici (Grad Zagreb)

Ova datoteka služi Android aplikaciji **Režije**: [`cjenici.json`](cjenici.json) sadrži cijene plina, struje i vode
za kućanstva u Gradu Zagrebu, prepisane iz službenih izvora. Aplikacija je jednom mjesečno preuzima i nove cijene
nudi korisniku na prihvaćanje.

| Usluga | Opskrbljivač | Službeni izvori |
|---|---|---|
| Struja | HEP Elektra (energija), HEP ODS (mreža) | hep.hr/elektra, hep.hr/ods, Uredbe Vlade RH u Narodnim novinama |
| Plin | Međimurje-plin, javna usluga na području Gradske plinare Zagreb | Odluke HERA-e i Vlade RH (subvencija) u Narodnim novinama, zagreb.medjimurje-plin.hr |
| Voda | Vodoopskrba i odvodnja d.o.o. (ViO) | vio.hr → Cjenik vodnih usluga |

- Svi iznosi su **bez PDV-a**, osim ključeva `fiksno_*` kod vode (ViO ih objavljuje s PDV-om).
- `odMjeseca`: cjenik vrijedi od tog mjeseca do idućeg cjenika iste usluge.
- `potvrdjenoDo`: zadnji mjesec za koji su cijene potvrđene službenim izvorom (aplikacija nakon toga upozorava).
- `provjereno`: kad su službeni izvori zadnji put pregledani (provjera jednom mjesečno, oko 25.).
- `nadzor`: službene stranice koje aplikacija prati kao rezervu.

Prije svake objave: `python alati/provjeri.py cjenici.json`. Povijest provjera je u [PROVJERE.md](PROVJERE.md).

Ovo nisu službeni podaci HEP-a, Međimurje-plina ni ViO-a; vrijedi ono što piše u njihovim odlukama i na računima.
