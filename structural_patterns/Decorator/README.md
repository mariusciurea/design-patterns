
# Structural Design Pattern — **Decorator** (aplicat pe `Movie`)

> Acest document sintetizează pattern-ul **Decorator** și face trimitere directă la clasele și metodele din scriptul `movie_decorator.py`:
> `Movie`, `Movie.from_string`, `Movie.is_classic`, `Movie.tag`, `Movie.afiseaza`, `MovieDecorator`, `BadgeDecorator`, `SpoilerSafeDecorator`, `HighlightClassicDecorator`, `RatingEmojiDecorator`.

## TL;DR
- `@classmethod` și `@staticmethod` (ex.: `Movie.from_string`, `Movie.is_classic`) sunt **decoratori de limbaj** Python, **nu** *Decorator (structural)*.
- *Decorator* (structural) înseamnă **împachetarea** unui obiect (`Movie`) într-un altul compatibil (`MovieDecorator` și variantele concrete) pentru a-i **adăuga comportament** la **runtime**, fără a modifica clasa de bază.

---

## Componentele cheie
- **Component (interfață/contract):** `MovieComponent.afiseaza()`
- **Component concret:** `Movie`
  - Construcție prin fabrică: `Movie.from_string(s: str)`
  - Utilitar static: `Movie.is_classic(year: int) -> bool`
  - Etichetare: `Movie.tag() -> str` ("clasic"/"modern")
  - Punct de extensie: `Movie.afiseaza() -> str`
- **Decorator de bază:** `MovieDecorator(MovieComponent)` — deține un component și delegă `afiseaza()`
- **Decoratori concreți:**
  - `BadgeDecorator` — adaugă `[badge: ...]`
  - `SpoilerSafeDecorator` — maschează segmente sensibile (ex.: „(prost)” → „(…)”)
  - `HighlightClassicDecorator` — prefixează `**CLASIC**` folosind `Movie.tag()`/`Movie.is_classic()`
  - `RatingEmojiDecorator` — adaugă ⭐ pe baza `_rating`

---

## Diagrama (textuală)
```
Client
  └─> HighlightClassicDecorator
        └─> SpoilerSafeDecorator
              └─> RatingEmojiDecorator
                    └─> BadgeDecorator
                          └─> Movie (componentul concret)
```

---

## Fragment de cod (extras din `movie_decorator.py`)
```python
class MovieComponent:
    def afiseaza(self) -> str: ...

class Movie(MovieComponent):
    @classmethod
    def from_string(cls, s: str) -> "Movie": ...

    @staticmethod
    def is_classic(year: int) -> bool: ...

    def tag(self) -> str: ...
    def afiseaza(self) -> str: ...

class MovieDecorator(MovieComponent):
    def __init__(self, component: MovieComponent):
        self._component = component
    def afiseaza(self) -> str:
        return self._component.afiseaza()
```

**Compoziție la runtime:**
```python
base = Movie.from_string("Calaretul fara cap (prost)|1590|9.2")
decorated = HighlightClassicDecorator(
    SpoilerSafeDecorator(
        RatingEmojiDecorator(
            BadgeDecorator(base, badge="TopRated")
        )
    )
)
print(decorated.afiseaza())
```

---

## De ce soluția reflectă *Decorator* (Structural)
- Obiectele decorate **respectă aceeași interfață** (`afiseaza()` din `MovieComponent`).
- Decoratorii **apelează** componentul (delegare) și **adaugă** comportament (concatenări, filtrări, evidențiere).
- Poți **combina** decoratori în lanț (ordinea contează) fără a atinge clasa `Movie`.

---

## Când să folosești *Decorator*
- Ai nevoie de **extensii opționale și combinabile** (ex.: badge + spoiler-safe + highlight) ce pot fi activate **dinamic**.
- Nu vrei să creezi o ierarhie mare de clase prin moștenire (explozie de combinații).

**Alternativă:** *Strategie* pentru a **înlocui** o logică (ex.: formatarea afișării) cu implementări interschimbabile, nu pentru a **acumula** comportamente.

---

## Rulare
```bash
python3 movie_decorator.py
```
Așteaptă-te la o ieșire similară cu:
```
Interstellar (2014) — rating 8.6. Movie is classic: False (modern) [badge: TopRated] ⭐⭐
**CLASIC** Calaretul fara cap (…) (1590) — rating 9.2. Movie is classic: True (clasic) [badge: TopRated] ⭐⭐⭐
Alo aterizeaza strabunica (2111) — rating 2.8. Movie is classic: False (modern) [badge: TopRated] ⭐
```
(
Ordinea și conținutul exact depind de compoziția decoratori-lor și de lista de filme.)

---

## Notă despre `@classmethod` / `@staticmethod`
- `Movie.from_string` și `Movie.is_classic` folosesc **decoratori de limbaj** Python (`@classmethod`, `@staticmethod`).
- Aceștia **nu** sunt *Decorator (structural)*, dar pot coexista cu el, așa cum se vede în `movie_decorator.py`.

---

## Checklist rapid
- [x] Interfață comună (`MovieComponent.afiseaza`)
- [x] Component concret (`Movie`)
- [x] Decorator de bază (`MovieDecorator`)
- [x] Decoratori concreți care **apelează** și **extind** comportamentul
- [x] Compoziție **dinamică** la runtime

