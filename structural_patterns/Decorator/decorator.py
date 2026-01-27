
# -*- coding: utf-8 -*-
# movie_decorator.py — Exemplu de Structural Design Pattern: Decorator
# Acest script pornește de la clasa ta `Movie` și o adaptează pentru a demonstra pattern-ul
# Decorator (structural). Păstrează referințele cheie: `from_string`, `is_classic`, `tag`, `afiseaza`.
from __future__ import annotations
from typing import Dict, Optional


class MovieComponent:
    """Interfața/contractul comun (componentul) pentru Decorator pattern."""

    def afiseaza(self) -> str:
        raise NotImplementedError


class Movie(MovieComponent):
    def __init__(self, title: str, year: int, rating: float):
        self._title = str(title)
        self._year = int(year)
        self._rating = float(rating)

    @classmethod
    def from_string(cls, s: str) -> "Movie":
        """Fabrică ce construiește un Movie dintr-un string "titlu|an|rating".
        - face conversia la tipuri
        - validează formatul
        """
        if s.count("|") != 2:
            raise ValueError("Format invalid: trebuie exact 3 câmpuri separate prin '|'")
        title, year, rating = s.split("|")
        try:
            year = int(year)
        except ValueError:
            raise ValueError("Valoare an trebuie să fie întreg!")
        try:
            rating = float(rating)
        except ValueError:
            raise ValueError("Valoare rating trebuie să fie număr real!")
        return cls(title, year, rating)

    @staticmethod
    def is_classic(year: int) -> bool:
        return year < 2000

    def tag(self) -> str:
        return "clasic" if self._year < 2000 else "modern"

    def afiseaza(self) -> str:
        return (
            f"{self._title} ({self._year}) — rating {self._rating}. "
            f"Movie is classic: {Movie.is_classic(self._year)} ({self.tag()})"
        )


class MovieDecorator(MovieComponent):
    """Decoratorul de bază — deține o referință la un MovieComponent și delegă afiseaza()."""

    def __init__(self, component: MovieComponent):
        self._component = component

    def afiseaza(self) -> str:
        return self._component.afiseaza()


class BadgeDecorator(MovieDecorator):
    """Adaugă un badge textual la rezultatul lui afiseaza()."""

    def __init__(self, component: MovieComponent, badge: str):
        super().__init__(component)
        self._badge = badge

    def afiseaza(self) -> str:
        base = super().afiseaza()
        return f"{base} [badge: {self._badge}]"


class SpoilerSafeDecorator(MovieDecorator):
    """Înlocuiește anumite secvențe considerate „spoiler” în textul rezultat."""

    def __init__(self, component: MovieComponent, replacements: Optional[Dict[str, str]] = None):
        super().__init__(component)
        self._replacements = replacements or {"(prost)": "(…)"}

    def afiseaza(self) -> str:
        text = super().afiseaza()
        for k, v in self._replacements.items():
            text = text.replace(k, v)
        return text


class HighlightClassicDecorator(MovieDecorator):
    """Evidențiază filmele clasice (prefixează textul cu **CLASIC**).

    Se bazează pe metodele existente din Movie: `tag()` și `is_classic()` (prin duck typing).
    """

    def afiseaza(self) -> str:
        text = super().afiseaza()
        comp = self._component
        # Încercăm să detectăm dacă e clasic folosind tag()/is_classic/_year
        is_clasic = None
        if hasattr(comp, "tag"):
            try:
                is_clasic = (comp.tag() == "clasic")  # type: ignore[attr-defined]
            except Exception:
                is_clasic = None
        if is_clasic is None and hasattr(comp, "_year"):
            try:
                is_clasic = Movie.is_classic(getattr(comp, "_year"))  # type: ignore[attr-defined]
            except Exception:
                is_clasic = False
        if is_clasic:
            return "**CLASIC** " + text
        return text


class RatingEmojiDecorator(MovieDecorator):
    """Adaugă un „emoji rating” în funcție de scorul numeric dacă este disponibil."""

    def afiseaza(self) -> str:
        text = super().afiseaza()
        rating = getattr(self._component, "_rating", None)
        if isinstance(rating, (int, float)):
            if rating >= 8.5:
                stars = " ⭐⭐⭐"
            elif rating >= 7.0:
                stars = " ⭐⭐"
            else:
                stars = " ⭐"
            return text + stars
        return text


def demo() -> None:
    movies = [
        "Interstellar|2014|8.6",
        "Alo aterizeaza strabunica|2111|2.8",
        "Calaretul fara cap (prost)|1590|9.2",
    ]
    for s in movies:
        base = Movie.from_string(s)
        # Compoziție dinamică de decoratori (ordonarea contează)
        decorated = HighlightClassicDecorator(
            SpoilerSafeDecorator(
                RatingEmojiDecorator(
                    BadgeDecorator(base, badge="TopRated")
                )
            )
        )
        print(decorated.afiseaza())


if __name__ == "__main__":
    demo()
