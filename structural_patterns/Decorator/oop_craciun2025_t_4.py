"""
3.
Creeaza o clasa Movie cu atribute: title, year, rating.
Scrie un @classmethod from_string(cls, s: str) care primeste un string de forma:
"Interstellar|2014|8.6"
Cerinte:
year trebuie convertit la int, rating la float
daca formatul e gresit (nu are exact 3 campuri), genereaza ValueError
Creeaza o lista de 3 filme din string-uri si afiseaza-le.

4.
In clasa Movie, adauga un @staticmethod is_classic(year: int) care returneaza True daca year < 2000.
Adauga o metoda de instanta tag() care returneaza:

"classic" daca filmul e classic
"modern" altfel

Testeaza pe 2 filme (unul <2000 si unul >=2000).

"""


class Movie:
    def __init__(self,title: str, year: int, rating: float):
        self._title = str(title)
        self._year = int(year)
        self._rating = float(rating)

    @classmethod
    def from_string(cls, s: str):
        if str.count(s,"|") != 2:
          raise ValueError(f"Am mai mult de 3 campuri .")
        title,year,rating = s.split("|")
        try:
           year = int(year)
        except ValueError:
           raise ValueError(f"Valoare an trebuie sa fie intreg!")
        return cls(title, int(year), float(rating))

    def afiseaza(self):
        return f"{self._title} ({self._year}) — rating {self._rating}. Movie is classic: {Movie.is_classic(self._year)} ({Movie.tag(self)})"

    @staticmethod
    def is_classic(year: int):
        return year < 2000

    def tag(self):
        return "clasic" if self._year < 2000 else "modern"


if __name__ == "__main__":
    # movie = Movie.from_string("Interstellar|2014|8.6")
    # print(movie.afiseaza())

    movies = [
    "Interstellar|2014|8.6",
    "Alo aterizeaza strabunica|2111|2.8",
    "Calaretul fara cap (prost)|1590|9.2",
    ]

    for movie in movies:
        f = Movie.from_string(movie)
        print(f.afiseaza())

