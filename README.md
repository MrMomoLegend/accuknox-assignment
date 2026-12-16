# accuknox-assignment

Solutions to AccuKnox's AI Security Engineer Trainee assignment, implemented with Python 3.13.5.

## Books API to SQLite

Run `python books_api\books.py` (install dependencies first with `python -m pip install -r books_api\requirements.txt`). The script fetches Python book listings from the Open Library Search API, saves them to `books_api\books.db`, and prints the books. Assumption: Open Library is the books API, and repeated books are identified by title and author.

## Scores chart

Install dependencies with `python -m pip install -r scores_chart\requirements.txt`. In one terminal, run `uvicorn api:app` from `scores_chart`; in another, run `python scores.py` from that directory. The FastAPI endpoint serves 10 sample students; the script prints their average and saves `scores_chart.png`. Assumption: the scores are illustrative sample data served by this project's API, not fetched from an external service.

![Scores chart](scores_chart/scores_chart.png)

## CSV user import

No install is needed; the importer uses only Python's standard library. Run `python csv_import\import_users.py`. The script reads `csv_import\users.csv`, normalizes names and emails, stores accepted rows in `csv_import\users.db`, and reports the counts and stored users. Assumption: rows with an empty name or an email without `@` are invalid; duplicate emails are skipped.

## Written answers

Answers for assignments 2 and 3 will be added in [written-answers.md](written-answers.md).

## Security notes

SQL inserts use parameterized queries, and HTTP API requests have explicit timeouts.

## Related projects

- Python: [ai-orchestrator](https://github.com/MrMomoLegend/ai-orchestrator)
- Database: [cm3010-databases](https://github.com/MrMomoLegend/cm3010-databases)