# GTM Toolkit

Tools for building and running B2B outbound pipeline -- from account scoring to call research to reply handling.

Built with Python, Claude API (Anthropic), Exa API, and Streamlit.

## Tools

### Lead Scorer
Score companies against any ICP using website scraping, Exa news search, and hiring signal detection. Claude grades each company 0-100 with a verdict, top signal, and reasoning.

- **Input:** CSV of company domains or paste directly
- **Output:** Ranked, scored CSV with grades (A/B+/B/C/D/F)
- **Speed:** 5 companies in ~63 seconds
- **Run:** `python3 lead-scorer/lead_scorer.py leads.csv --icp "your ICP here"`
- **UI:** `streamlit run lead-scorer/lead_scorer_app.py`

### Call Intel
Pre-call research briefs in under 40 seconds. Runs 5 parallel research prompts (website scrape, company news, broader news, hiring signals, person content) and synthesizes into a single brief.

- **Input:** Company domain + optional person name
- **Output:** Research brief saved to `call_briefs/`
- **Example:** [Sample brief on Aidoc, a healthcare AI company](call-intel/sample-brief-aidoc.md) (fact-checked and edited)
- **Speed:** ~37 seconds per company
- **Run:** `python3 call-intel/call_intel.py mntn.com --person "Andrew Celaya"`
- **UI:** `streamlit run call-intel/call_intel_app.py`

### Reply Classifier
Classifies inbound replies into 10 categories (INTERESTED, REFERRAL, OBJECTION, OOO, BOUNCE, etc.), extracts key details, and generates suggested reply drafts. Priority-sorted.

- **Input:** Single reply (paste) or batch CSV
- **Output:** Classified CSV sorted by priority
- **Accuracy:** 10/10 on a small test set of made-up replies
- **Sample data:** `test_replies.csv` and `classified_test_replies.csv` are fictional. No real prospects or companies.
- **Run:** `python3 reply-classifier/reply_classifier.py replies.csv`
- **UI:** `streamlit run reply-classifier/reply_classifier_app.py`

### Enrichment Pipeline
Researches each company through its website, recent news, and hiring activity, then uses Claude to extract structured data and score it against your ICP. See the [full docs](enrichment-pipeline/README.md).

- **Input:** CSV of company domains, or a comma-separated list
- **Output:** Enriched CSV with industry, size, funding, tech stack, key people, hiring roles, news, score, and verdict
- **Speed:** ~12 seconds per company
- **Run:** `python3 enrichment-pipeline/enrich.py domains.csv --icp "your ICP here"`

### Outbound Engine (demo)
Runs the full flow on fictional healthcare accounts: research, personalized email, approval, reply handling, follow-up, and a pipeline report. Nothing is sent. See the [full docs](outbound-engine/README.md).

- **Input:** Eight fictional accounts with sample sources and replies
- **Output:** `report.html` and `run.json`
- **Run:** `python3 outbound-engine/engine.py` (replays a recorded run, no API key needed)

## Setup

```bash
git clone https://github.com/kalmgtm/gtm-toolkit.git
cd gtm-toolkit
cp .env.example .env
# Add your API keys to .env
pip install requests anthropic exa-py streamlit beautifulsoup4 python-dotenv
```

## Stack
- **AI:** Claude API (Anthropic) for scoring, synthesis, classification, and email generation
- **Research:** Exa API for real-time company news, hiring signals, and person content
- **UI:** Streamlit for interactive dashboards
- **Language:** Python
