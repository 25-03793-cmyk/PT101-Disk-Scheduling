def sstf(head, requests):
    pending = list(requests)
    current = head
    path = []
    while pending:
        nearest = min(pending, key=lambda r: abs(r - current))
        pending.remove(nearest)
        path.append((nearest, True))
        current = nearest
    return path
