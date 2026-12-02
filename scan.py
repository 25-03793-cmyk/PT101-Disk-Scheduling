def scan(head, requests, disk_min, disk_max, direction):
    if direction == "R":
        first = sorted(r for r in requests if r >= head)
        second = sorted((r for r in requests if r < head), reverse=True)
        boundary = disk_max
    else:
        first = sorted((r for r in requests if r <= head), reverse=True)
        second = sorted(r for r in requests if r > head)
        boundary = disk_min

    path = [(r, True) for r in first]

    last_position = path[-1][0] if path else head
    if last_position != boundary:
        path.append((boundary, False))

    path += [(r, True) for r in second]
    return path
