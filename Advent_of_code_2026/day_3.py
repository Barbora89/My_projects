import requests
from functools import lru_cache

url = "https://adventofcode.com/2026/day/3/input"

@lru_cache(maxsize=10)
def load_values(target_url):
    session = "53616c7465645f5f94783e7083f68efc1be5d17afe3b6b0ef190527e73a696b7e0dcfd699f6dfaa1b47cf7b326a2b23d86c2731ad5cfecd9335f6f36ba6875cf"
    response = requests.get(target_url,
        cookies={"session": session}
    )
    return response.text.strip().splitlines()

def part_1():
    radky = len(mapa)
    sloupce = len(mapa[0])
    pocet = 0 

    for r in range(radky):
        for s in range(sloupce):
            if mapa[r][s] != "#":
                continue
            max_delka = min(radky - r, sloupce - s)
            for d in range(1, max_delka):
                if (
                    mapa[r][s + d] == "#"
                    and mapa[r + d][s] == "#"
                    and mapa[r + d][s + d] == "#"
                ):
                    pocet += 1

    return pocet
mapa = load_values(url)
vysledek = part_1()
print("Počet čtverců:", vysledek)