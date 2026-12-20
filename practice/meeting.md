# Find a meeting point

Original exercise · [Why practice this for Google?](../companies/google.md)

Implement `meeting(board)` on a rectangular list of strings with one A, one B, walls (#) and open cells (.). Each person moves one cell per second horizontally or vertically and may wait. Both start cells are traversable. Only a dot can be the destination. Return the zero-based (row, column) with earliest joint arrival, breaking ties by row then column. Return None if impossible.

- `["A..B"]` → `(0, 1)`
- `["A#B","..."]` → `(1, 1)`
- `["AB"]` → None

**Follow-up** — Which part changes if each cell has a positive travel cost?

Run `python3 -m unittest test_practice.Practice.test_meeting` from the root.

<details>
<summary>After your attempt · reasoning and complexity</summary>

Run BFS from each start. For dots in both distance maps, minimize (maximum distance, row, column). A single multi-source BFS gives only the nearer distance. Time and memory are O(rows × columns). Weighted entry costs call for two Dijkstra runs.

[Compare the Python implementation](../reference.py)

</details>

[Back to the practice index](../README.md)
