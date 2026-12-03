import requests
import math  
from functools import lru_cache

url = "https://adventofcode.com/2026/day/1/input"

@lru_cache(maxsize=10)
def load_values(target_url):
    session = "53616c7465645f5f94783e7083f68efc1be5d17afe3b6b0ef190527e73a696b7e0dcfd699f6dfaa1b47cf7b326a2b23d86c2731ad5cfecd9335f6f36ba6875cf"
    response = requests.get(target_url,
        cookies={"session": session}
    )
    return response

def part_1():
    #numbers = [57,57,55,57,76,78,57,45,43,78,43,76,43,78,57,45,57,76,43,43,76]
    numbers =  [int(radek) for radek in load_values(url).text.strip().splitlines()]
    nejcastejsi = sorted(set(numbers), key=numbers.count, reverse=True)[:3]
    vysledek = math.prod(nejcastejsi)
    return vysledek
print("part_1:", part_1())

def part_2():
    #numbers = [57,57,55,57,76,78,57,45,43,78,43,76,43,78,57,45,57,76,43,43,76]
    numbers =  [int(radek) for radek in load_values(url).text.strip().splitlines()]
    nejcastejsi = sorted(set(numbers), key=numbers.count)[:3]
    vysledek = math.prod(nejcastejsi)
    return vysledek
print("part_2:", part_2())
