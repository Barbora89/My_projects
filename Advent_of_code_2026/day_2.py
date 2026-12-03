import requests
from functools import lru_cache

url = "https://adventofcode.com/2026/day/2/input"

@lru_cache(maxsize=10)
def load_values(target_url):
    session = "53616c7465645f5f94783e7083f68efc1be5d17afe3b6b0ef190527e73a696b7e0dcfd699f6dfaa1b47cf7b326a2b23d86c2731ad5cfecd9335f6f36ba6875cf"
    response = requests.get(target_url,
        cookies={"session": session}
    )
    return response.text.strip()


def part_1():
    waypoints = ['r','o','y','g','b','v']
    #travel = ['v','v','v','v','v','v']
    travel = load_values(url)
    start_point = 'r'
    distance = 0
    start = waypoints.index('r')

    for point in travel:
        start_index = waypoints.index(start_point)
        end_index = waypoints.index(point)
        if end_index > start_index:
           distance += end_index - start_index
        else:
           distance += len(waypoints) - start_index + end_index
        start_point = point
    return distance
print("part_1:", part_1())
    
