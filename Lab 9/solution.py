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


def _mutate(path, distances):
    depot, cities, split = _unpack(path)
    change = random.randrange(4)

    if change == 0:
        i, j = random.sample(range(len(cities)), 2)
        cities[i], cities[j] = cities[j], cities[i]

    elif change == 1:
        i, j = sorted(random.sample(range(len(cities)), 2))
        cities[i:j + 1] = reversed(cities[i:j + 1])

    elif change == 2:
        city = cities.pop(random.randrange(len(cities)))
        cities.insert(random.randrange(len(cities) + 1), city)

    else:
        split = max(1, min(len(cities) - 1, split + random.choice([-1, 1])))
        return _make_path(depot, cities, split)

    return _choose_split(depot, cities, distances)


def _small_improvement(path, distances):
    depot, cities, _ = _unpack(path)
    current = cost(path, distances)

    if len(cities) < 3:
        return path

    for _ in range(min(8, len(cities))):
        start = random.randrange(len(cities) - 1)
        end = min(len(cities), start + random.randint(2, 5))
        candidate_cities = cities[:]
        candidate_cities[start:end] = reversed(candidate_cities[start:end])
        candidate = _choose_split(depot, candidate_cities, distances)

        if cost(candidate, distances) < current:
            return candidate

    return path


def ga_tsp2(initial_population, distances, generations):
    if initial_population is None or distances is None or generations is None:
        raise ValueError('Invalid_argument')

    if generations <= 0:
        raise ValueError('Invalid_argument')

    population = list(initial_population)

    if not population:
        return None

    size = len(population)
    best = min(population, key=lambda path: cost(path, distances))

    for generation in range(generations):
        population.sort(key=lambda path: cost(path, distances))

        if cost(population[0], distances) < cost(best, distances):
            best = population[0]

        survivors = max(1, size // 8)
        next_population = population[:survivors]

        while len(next_population) < size:
            parent1 = _pick_parent(population, distances)
            parent2 = _pick_parent(population, distances)

            if random.random() < 0.85:
                child = _crossover(parent1, parent2, distances)
            else:
                child = parent1

            if random.random() < 0.35:
                child = _mutate(child, distances)

            if random.random() < 0.12:
                child = _small_improvement(child, distances)

            next_population.append(child)

        population = next_population

    final_best = min(population, key=lambda path: cost(path, distances))
    return min((best, final_best), key=lambda path: cost(path, distances))
