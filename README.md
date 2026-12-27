# Croma Weekly Sales Feeds Analysis

## Project overview

This project processes six weeks of weekly sales feeds from three sources:

- Web
- App
- Marketplace

The objective is to clean and reconcile sales data, analyse channel performance using SQL, validate business claims, and prepare a management review.

## Project structure

```text
Croma_Capstone/
│
├── data/                   # Original input files (not committed)
├── out/
│   ├── clean_sales.csv
│   ├── rejection_report.csv
│   └── reconciliation.csv
│
├── ai/
│   ├── prompt.txt
│   ├── note_draft.txt
│   └── note_audit.md
│
├── pipeline.py
├── run_sql.py
├── run_all.py
├── queries.sql
├── draft_note.py
├── results.json
├── FRAMING.md
├── DASHBOARD.md
├── DECISIONS.md
├── MEMO.md
├── AI_LOG.md
├── requirements.txt
├── .gitignore
└── README.md
```

## Requirements

- Python 3
- pandas
- SQLite (included with Python)
- requests only if real AI API mode is added

Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

## Input data

Place the supplied input files in the local `data/` folder.

The input files include:

- 18 weekly sales CSV files
- `products.csv`
- `city_map.csv`
- `fake_reply.json`

The input data is intentionally excluded from GitHub.

## Run the complete project

From the project root folder, run:

```powershell
python run_all.py
```

This runs the following stages in order:

1. `pipeline.py` – cleans and reconciles weekly sales feeds.
2. `run_sql.py` – loads the clean sales and product data into SQLite and executes SQL analysis.
3. `draft_note.py` – builds a CRAFT prompt and generates the fake AI note.

## Main outputs

### Pipeline outputs

- `out/clean_sales.csv`
- `out/rejection_report.csv`
- `out/reconciliation.csv`

### Analysis outputs

- `results.json`
- `croma.db` (local database, not committed)

### AI outputs

- `ai/prompt.txt`
- `ai/note_draft.txt`
- `ai/note_audit.md`

## Key findings

- Total rows received: 174,175.
- Rows kept: 138,066.
- Rows rejected: 36,109.
- App has the highest total net revenue.
- Web has the highest net revenue per active week.
- Marketplace has the highest net revenue per order.
- Marketplace Weeks 4–6 were rejected due to header mismatches, so its six-week trend cannot be confirmed.

## Business claim verdicts

| Team | Claim verdict |
|---|---|
| Marketing | Rejected |
| Merchandising | Rejected |
| Finance | Cannot tell |

## AI audit

Eight claims in the supplied AI-generated note were checked:

- Claims checked: 8
- Claims passed: 3
- Claims failed: 5

## Important limitations

Marketplace Weeks 4–6 are unavailable in the main analysis because of header mismatches. The Marketplace alias mapping is treated only as a separate what-if scenario, not confirmed revenue.

The analysis is descriptive and does not establish causation or incremental marketing return.

## Reproducibility

Run `python run_all.py` from the project root after placing the supplied input files in `data/` and installing dependencies.