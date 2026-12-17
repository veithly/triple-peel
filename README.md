# Triple peel

A dependency-free Python 3.9+ planner for networks of three-way recovery
rules. A group of four items can start if every three-item subset is a rule.
Thereafter a rule can restore one item from two already available items.
Find a full schedule, or check one supplied by another party.

```python
>>> from triple_peel import plan, verify
>>> rules = [(0,1,2), (0,1,3), (0,2,3), (1,2,3), (0,3,4), (2,4,5)]
>>> schedule = plan(6, rules)
>>> schedule
((0, 1, 2, 3), ((0, 3, 4), (2, 4, 5)))
>>> verify(6, rules, schedule)
True
>>> plan(7, rules) is None
True

```

Use labels from 0 through size minus one. Order and duplicate rules are
irrelevant. Invalid networks raise ValueError. A malformed schedule returns
False. The seed search is exhaustive; for a fixed seed, activating a new item
can never invalidate later recovery, so a greedy closure is complete. With n
vertices and m distinct rules the simple implementation costs at most
O(m log m + n^4 (1 + n m)) time and O(n + m) working memory. Intended for
small networks. Run python -m unittest -q and python -m doctest README.md.
MIT licensed.
