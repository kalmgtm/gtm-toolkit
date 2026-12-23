# Outbound Engine (demo)

A small outbound system from account research to follow-up and reporting, shown on a healthcare AI example.

**Every company, person and reply is fictional. Approval is simulated and nothing is sent.** It shows how the system works and makes no claim about results.

```mermaid
flowchart LR
  A[Accounts] --> B{Fit, date, right company}
  B -->|pass| C[Research agent]
  C --> D{Quotes match source}
  D --> E[Writing agent]
  E --> F{Numbers, length, wording}
  F --> G[Person approves]
  G --> H[Reply or follow-up agent]
  H --> I[Report]
```

## Run it

```bash
python3 engine.py          # replays a recorded run: no API key, no packages
python3 engine.py --ask    # approve each draft yourself
python3 test_engine.py

pip install anthropic      # only for a new run
python3 engine.py --live   # needs ANTHROPIC_API_KEY
```

Then open `report.html`.

## Design choices

- **Code decides, AI writes.** Fit, dates, approval and opt-outs are plain Python with tests. Claude handles research, writing and reading replies.
- **Weak accounts stop before any AI call.** Three of the eight are stopped for free: wrong size, old evidence, and a source about a similarly named company.
- **Quotes are checked word for word** against the source. Numbers in an email must appear in the source too.
- **One retry, then a person.** A draft that fails its checks twice goes to review.
- **Opt-outs always win**, whatever the AI drafts.

## Limits

- Accounts come from a file. A real version would pull them from a CRM and research tools.
- The checks can't tell whether a claim is a fair reading of its source. That is why a person approves every email.
- One recorded run on eight made-up accounts is a demo, not an accuracy test.
