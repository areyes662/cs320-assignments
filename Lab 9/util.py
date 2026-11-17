# Provides utility functions:
# 1. A cost function for a path.
# 2. A function to find the lowest cost (best cost) path in a population.
# 3. A function to confirm a path is valid.
#
# A path starts and ends at the depot (path[0]) and has one depot stop
# in the middle. Truck 1 drives from the start to the middle depot stop,
# truck 2 drives from the middle depot stop to the end.
import sys
import math


def _leg_cost(path, start, end, distances):
    result = 0
    for i in range(start, end):
        result += distances[(path[i], path[i + 1])]
    return result


def cost(path, distances):
    # instead of returning None or raising an exception, an invalid path
    # gets a very high cost so that the algorithm avoids it.
    if (not valid_path(path)):
        return sys.maxsize
    # every city must be visited (distances holds n * n entries)
    num_cities = math.isqrt(len(distances))
    if (len(set(path)) != num_cities):
        return sys.maxsize
    for c in path:
        if ((c, c) not in distances):
            return sys.maxsize
    middle = path.index(path[0], 1)
    truck1 = _leg_cost(path, 0, middle, distances)
    truck2 = _leg_cost(path, middle, len(path) - 1, distances)
    return max(truck1, truck2)


def valid_path(path):
    # depot, city, depot, city, depot is the shortest valid path
    if (path is None) or (len(path) < 5):
        return False
    depot = path[0]
    if (path[-1] != depot):
        return False
    if (path[1:-1].count(depot) != 1):
        return False
    middle = path.index(depot, 1)
    # each truck visits at least one city
    if (middle == 1) or (middle == len(path) - 2):
        return False
    cities = path[1:middle] + path[middle + 1:-1]
    return len(cities) == len(set(cities))


def best_path(list_of_paths, distances):
    bp = list_of_paths[0]  # best path
    bc = cost(bp, distances)  # corresponding best cost
    for p in list_of_paths:
        if (cost(p, distances) < bc):
            bp = p
            bc = cost(p, distances)
    return bp
