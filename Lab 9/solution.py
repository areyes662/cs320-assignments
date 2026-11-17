import random
from util import cost


def _unpack(path):
    depot = path[0]
    middle = path.index(depot, 1)
    cities = list(path[1:middle]) + list(path[middle + 1:-1])
    return depot, cities, middle - 1

def _make_path(depot, cities, split):
    return tuple([depot] + cities[:split] + [depot] + cities[split:] + [depot])

def _choose_split(depot, cities, distances):
    best_split = 1
    best_score = float('inf')

    for split in range(1, len(cities)):
        path = _make_path(depot, cities, split)
        score = cost(path, distances)
        if score < best_score:
            best_score = score
            best_split = split

    return _make_path(depot, cities, best_split)

def _pick_parent(population, distances):
    choices = random.sample(population, min(3, len(population)))
    return min(choices, key=lambda path: cost(path, distances))

def _crossover(first, second, distances):
    depot, a, _ = _unpack(first)
    _, b, _ = _unpack(second)
    left, right = sorted(random.sample(range(len(a)), 2))

    child = [None] * len(a)
    child[left:right + 1] = a[left:right + 1]
    remaining = [city for city in b if city not in child]
    next_city = iter(remaining)

    for i in range(len(child)):
        if child[i] is None:
            child[i] = next(next_city)

    return _choose_split(depot, child, distances)