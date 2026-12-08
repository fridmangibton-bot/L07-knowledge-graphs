# Token cost: direct reading vs. knowledge graphs

## Cost per question

| method | cost per question | answer (full / partial) |
|---|---|---|
| Direct reading of both Excel files (row 9) | 9.0k | full (same 5 countries and numbers as via the graphs) |
| Via the graphs (row 10) | 10.3k | full, but only after reading `graph.json` directly; the two `graphify query` commands alone were partial (no figures) |

## Build cost of the graphs

| graph | build tokens (`subagent_total_tokens`) |
|---|---|
| kg-a | 60,501 |
| kg-b | 54,336 |
| **both** | **114,837** |

## Break-even

After `n` questions:

- Direct reading: `9,000 × n`
- Graphs: `114,837 + 10,300 × n`

**There is no break-even.** Each graph question cost 1,300 tokens more than a direct read, so the graphs never recover their build cost and the gap grows with every question.

A break-even exists only if a graph question costs less than 9.0k. It is then `n = 114,837 / (9,000 − graph cost per question)`, rounded up.

## Limits of these numbers

- Each cost per question is the growth in context between two `/context` readings, from one run of each method. It is not the billed token total.
- The 10.3k includes the extra steps needed after the queries returned no figures.

## When would I build a graph?

I would build a graph when the source material is too large to read for each question and many questions will reuse it. It also pays off when the questions follow relationships across many files, provided a test query returns the needed facts for clearly fewer tokens than a direct read. For two small Excel files and a question that needs a calculation over whole columns, as here, I would read the files directly.
