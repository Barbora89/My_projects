import requests
from functools import lru_cache
from collections import Counter

url = "https://adventofcode.com/2026/day/2/input"

@lru_cache(maxsize=10)
def load_values(target_url):
    session = "53616c7465645f5f94783e7083f68efc1be5d17afe3b6b0ef190527e73a696b7e0dcfd699f6dfaa1b47cf7b326a2b23d86c2731ad5cfecd9335f6f36ba6875cf"
    response = requests.get(target_url,
        cookies={"session": session}
    )
    return response.text.strip()



def calculate_distance(travel,waypoints,start_point='r'):
    distance = 0
    n = len(waypoints)

    for point in travel:
        start_index = waypoints.index(start_point)
        end_index = waypoints.index(point)
        if end_index > start_index:
           distance += end_index - start_index
        else:
           distance += len(waypoints) - start_index + end_index
        start_point = point
    return distance


def part_1():
    waypoints = ['r', 'o', 'y', 'g', 'b', 'v']
    travel = load_values(url)
    return calculate_distance(travel, waypoints)


def part_2():
    travel = load_values(url)
    waypoints = ['r', 'o', 'y', 'g', 'b', 'v']
    counts = Counter(travel)
    best_travel = []
    current = 'r'
    n = len(waypoints)

    # Sestavení optimálního pořadí (vždy volíme nejvzdálenější zbývající písmeno)
    for _ in range(len(travel)):
        curr_idx = waypoints.index(current)
        for step in range(n, 0, -1):
            candidate = waypoints[(curr_idx + step) % n]
            if counts[candidate] > 0:
                best_travel.append(candidate)
                counts[candidate] -= 1
                current = candidate
                break

    return calculate_distance(best_travel, waypoints)

print("part_1:", part_1())
print("part_2:", part_2())

