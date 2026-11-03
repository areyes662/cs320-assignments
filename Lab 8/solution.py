def bellman_ford(graph, start, remote):
    if graph is None or start is None or remote is None:
        raise ValueError("invalid argument")

    vertices = graph.vertices()
    edges = graph.edges()

    if start not in vertices or remote not in vertices:
        raise ValueError("vertex not in graph")

    if start == remote:
        raise ValueError("start and remote must be different")

    for edge in edges:
        weight = edge.get_value()
        if weight is None or weight <= 0:
            raise ValueError("edge weight must be positive")

    outward = find_path(vertices, edges, start, remote)

    blocked = set(outward)

    remaining = [edge for edge in edges if edge not in blocked]

    homeward = find_path(vertices, remaining, remote, start)

    return outward, homeward


def find_path(vertices, edges, source, destination):
    distance = {vertex: float("inf") for vertex in vertices}
    previous = {}

    distance[source] = 0

    for _ in range(len(vertices) - 1):
        changed = False

        for edge in edges:
            first, second = edge.ends()
            weight = edge.get_value()

            if distance[first] + weight < distance[second]:
                distance[second] = distance[first] + weight
                previous[second] = (first, edge)
                changed = True

            if distance[second] + weight < distance[first]:
                distance[first] = distance[second] + weight
                previous[first] = (second, edge)
                changed = True

        if not changed:
            break

    if distance[destination] == float("inf"):
        return None

    path = []
    current = destination

    while current != source:
        parent, edge = previous[current]
        path.append(edge)
        current = parent

    path.reverse()
    return path
