# SplitBill (demo target)

A tiny bill splitter used as the target repo for an issue-to-PR agent demo.
It intentionally ships with a few known bugs (see `ISSUES.md`). Pure Python standard library.

## Run

```bash
python -m splitbill.server      # http://localhost:8080
```

## Test

```bash
python -m unittest discover -s tests -t .
```

Some tests fail on purpose until the seeded bugs are fixed.

## Deploy (optional)

```bash
gcloud run deploy splitbill-demo --source . --region asia-southeast1 --allow-unauthenticated
```
