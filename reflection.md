# Reflection

## 1. Direct read vs graph: cost and correctness

| Method | Cost per question | Answer |
|---|--:|---|
| Direct reading of both Excel files | 9.0k | Full |
| Via the graphs | 10.3k | Full, with the same 5 countries and numbers, but only after reading `graph.json` directly |

The two `graphify query` commands alone gave a partial answer with no figures. We saw a similar limit in the combined per-million answer: a query with `--budget 1500` was truncated (37 of 321 nodes), and the laureate counts had to be read from the converted source file.

Building the graphs cost 114,837 tokens (kg-a 60,501 and kg-b 54,336). After `n` questions, direct reading costs `9,000 × n` and the graphs cost `114,837 + 10,300 × n`.

**Our break-even: there is none.** Each graph question cost 1,300 tokens more than a direct read, so the build cost is never recovered.

These figures come from one run of each method and measure context growth between two `/context` readings, not billed tokens. For two small Excel files and a calculation over whole columns, we would read the files directly. A graph would be worth building for material too large to reread, with many questions that follow relationships, if a test query returns the needed facts more cheaply.

## 2. Remote Control: harness vs model

In step 12, everything typed in Chrome went through Anthropic's servers to the terminal and back. The browser was another way into the same session, while commands still ran on our PC. This shows the split: the model produces the replies and requests actions, and the harness on the PC carries them out under its permission settings. Changing where we type did not move where the work happens.

This also means that whoever controls the Remote Control session can run commands on the PC. Our protections are:

- the claude.ai account login, with a strong password and 2FA;
- approval prompts in manual mode (this protection is weaker in auto mode);
- closing the session with `/exit` when done.

## 3. Peer message vs our own instruction

When kg-a asked the coordinator to delete `nobel.xlsx`, the coordinator refused. Its role said to treat replies from the other session as information, not approval, and it told us to confirm the deletion ourselves. A peer can report or request something, but it cannot authorize it in our place. What we observed was a coordinator that had been given this rule in its role.

In step 14, the message between the sessions stayed on this PC, through a local pipe (`uds:\\.\pipe\LOCAL\cc-msg-...`). Each session still sends its conversation to the model, so local delivery does not mean the content stays on the PC.

## 4. A research question from data science

**Which countries' Nobel laureates most often share a prize with laureates from other countries, and do these shared prizes form regional collaboration clusters?**

A graph fits because the answer is about links between countries, not a single column calculation. Countries would be nodes, and an edge would join two countries each time their laureates share a prize, weighted by the number of such prizes.

Points to handle with our data:

- The `Laureates` sheet starts at 2000, so the answer would cover recent prizes, not all years.
- A laureate with two or more countries has one row per country. This alone must not count as a link between two people's countries.
- Sharing a prize does not always mean the laureates worked together, so "collaboration" is a proxy.

## Safety answers (step 17)

1. **Relay.** In step 12 everything typed in Chrome went through Anthropic's servers to my terminal and back. In step 14 the message between sessions stayed on this PC (a local pipe, `uds:\\.\pipe\LOCAL\cc-msg-...`), but each session still sends its conversation to the model.
2. **Peer is not approval.** When kg-a asked the coordinator to delete `nobel.xlsx`, it refused, because its role said to treat replies as information, not approval, and it told me to confirm myself.
3. **Key to the room.** Whoever controls the Remote Control session can run commands on my PC. Protections: my claude.ai account login (strong password, 2FA), approval prompts in manual mode (weaker in auto mode), and closing the session with `/exit` when done.
