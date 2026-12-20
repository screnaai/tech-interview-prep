# Remove a connected group

Original exercise · [Why practice this for Uber?](../companies/uber.md)

Implement `grid(board, row, col)` on a rectangular list of strings. Replace the selected letter and every matching letter connected to it by up, down, left or right moves with dots. A dot selects nothing. Coordinates are valid and zero-based. Return a new list, leaving the input unchanged.

`grid(["RRB","RBR","BBR"], 0, 0)` → `["..B",".BR","BBR"]`

**Follow-up** — Now let the remaining letters fall straight down after each move. Preserve their vertical order.

Run `python3 -m unittest test_practice.Practice.test_grid` from the root.

<details>
<summary>After your attempt · reasoning and complexity</summary>

Mark cells when adding them to the stack so each enters once. Copying the board takes O(rows × columns) time and space even on a small component. For gravity, compact each column from the bottom after removal.

[Compare the Python implementation](../reference.py)

</details>

[Back to the practice index](../README.md)
