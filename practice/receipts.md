# Decode a receipt batch

Original exercise · [Why practice this for Stripe?](../companies/stripe.md)

Implement `receipts(batch)`. A nonempty batch holds records separated by `|`. Each record contains one or more uppercase ASCII letters, a colon, and 1–6 ASCII digits representing cents. Leading zeros are valid. Sum by identifier. Reject the entire batch with ValueError on any malformed record.

- `A:3|B:0|A:04` → `{"A": 7, "B": 0}`
- Empty string → `{}`
- `A:3|` → ValueError

**Follow-up** — The caller needs the index of the first invalid record. How can you preserve the original error contract?

Run `python3 -m unittest test_practice.Practice.test_receipts` from the root.

<details>
<summary>After your attempt · reasoning and complexity</summary>

Check the character set before conversion. A digit predicate alone may accept non-ASCII characters. A single pass over n characters costs O(n) time. Splitting allocates O(n) space. An indexed ValueError subclass preserves existing exception handling.

[Compare the Python implementation](../reference.py)

</details>

[Back to the practice index](../README.md)
