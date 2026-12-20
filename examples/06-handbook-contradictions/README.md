# 06 · Not code: contradictions in an employee handbook

Four short HR policies with four planted contradictions (leave notice,
personal laptops, working abroad, claim deadlines) and one decoy that only
*looks* different.

```
cd examples/06-handbook-contradictions
claude
```

> to me my agents: our new employee handbook is in handbook/ and goes out to
> all 400 staff on Monday. Before it does, find every place where the policies
> contradict each other. Write CONTRADICTIONS.md with the exact conflicting
> quotes (file and section for each), how much each one matters, and a
> suggested fix. Don't flag things that only look different but actually agree.

**What happened in our run:** four files are small enough for one careful
reader, so the skill's gate said no team was needed and Claude did the review
itself (138k tokens, 45 s). It found all four contradictions, quoted both sides,
rated each, proposed replacement wording, and correctly left the decoy (18 days
of annual leave, worded two ways) out. See `sample-output-CONTRADICTIONS.md`.

**Make it a team job:** point it at a real handbook (20+ policies), and it
splits the work by policy group plus one 🧠 heavy cross-checker. That plan is
in `references/presets.md` under "Long document review".
