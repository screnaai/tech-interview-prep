from collections import deque


def receipts(batch):
    totals = {}
    if not batch:
        return totals
    for item in batch.split("|"):
        name, _, value = item.partition(":")
        if not (name.isascii() and name.isalpha() and name.isupper()
                and value.isascii() and value.isdigit() and len(value) <= 6):
            raise ValueError("invalid receipt")
        totals[name] = totals.get(name, 0) + int(value)
    return totals


def neighbors(board, r, c):
    for i, j in ((r-1, c), (r+1, c), (r, c-1), (r, c+1)):
        if 0 <= i < len(board) and 0 <= j < len(board[0]):
            yield i, j


def grid(board, row, col):
    out = [list(line) for line in board]
    color = board[row][col]
    if color == ".":
        return board.copy()
    stack = [(row, col)]
    out[row][col] = "."
    while stack:
        for i, j in neighbors(board, *stack.pop()):
            if out[i][j] == color:
                out[i][j] = "."
                stack.append((i, j))
    return ["".join(line) for line in out]


def meeting(board):
    def distances(label):
        start = next((i, line.index(label)) for i, line in enumerate(board)
                     if label in line)
        dist = {start: 0}
        queue = deque([start])
        while queue:
            pos = queue.popleft()
            for i, j in neighbors(board, *pos):
                if board[i][j] != "#" and (i, j) not in dist:
                    dist[i, j] = dist[pos] + 1
                    queue.append((i, j))
        return dist
    a, b = distances("A"), distances("B")
    candidates = ((max(a[p], b[p]), p) for p in a.keys() & b.keys()
                  if board[p[0]][p[1]] == ".")
    return min(candidates, default=(0, None))[1]


def alert(times, k, window):
    for i in range(k-1, len(times)):
        if times[i] - times[i-k+1] < window:
            return times[i]
    return None
