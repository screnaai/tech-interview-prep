# Explain a rolling alert

Original exercise · [Why practice this for Amazon?](../companies/amazon.md)

Implement `alert(times, k, window)`. Input times are sorted integer seconds, duplicates allowed. Both k and window are positive integers. Return the earliest event time t with at least k events in (t − window, t], or None. Each repeated timestamp counts separately.

- `alert([0,60], 2, 60)` → None
- `alert([0,60,61], 2, 60)` → 61
- `alert([1,1,1], 3, 1)` → 1

**Follow-up** — You get a sorted stream instead of a list. How much history must you keep?

Run `python3 -m unittest test_practice.Practice.test_alert` from the root.

<details>
<summary>After your attempt · reasoning and complexity</summary>

At index i the kth latest event is i−k+1. If that event is too old, every earlier one is too old too. Compare the difference strictly against the window. A closed left boundary would make [0,60] trigger at 60. O(n) time and O(1) auxiliary space on a list. Keep a deque of the last k events for a stream.

[Compare the Python implementation](../reference.py)

</details>

[Back to the practice index](../README.md)
