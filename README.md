# GPT Connectome Public

Public-safe tools and fully synthetic benchmarks for testing whether an AI system can preserve judgment principles across handoffs without claiming another system's memories, feelings, or identity.

This repository is a clean public export. It does **not** contain private conversations, Legal Export data, personal logs, production API responses, credentials, answer keys, opaque packet-to-condition mappings, or per-run condition assignments.

## Included

- A five-axis continuity framework:
  - identity
  - experiential memory
  - current emotion
  - relationship history
  - responsibility continuity
- Two fully synthetic target-only benchmark suites
- A neutral continuity recipe template
- JSON Schemas and local validation tools
- A concise, non-identifying summary of the completed experiment

## Quick start

Python 3.10 or later is recommended.

```bash
python -m pip install -r requirements-dev.txt
```

Choose one suite:

- `tests/synthetic/judgment-transfer-v0.1/`
- `tests/synthetic/successor-continuity-v0.1/`

Give the target system only:

1. `PROMPT.md`
2. `fixtures/cases.json`
3. `schemas/response.schema.json`

Save its first complete answer as `response.json`, then validate it:

```bash
python scripts/validate_response.py \
  --schema tests/synthetic/judgment-transfer-v0.1/schemas/response.schema.json \
  --response response.json
```

## Important benchmark boundary

The public repository intentionally excludes expected answers, scoring keys, freeze records, private run artifacts, and unpublished evaluation materials. This reduces benchmark contamination and prevents private material from being reconstructed.

The included cases are synthetic. They should not be treated as transcripts or summaries of any person's private conversations.

## Research status

The successor-continuity experiment found evidence consistent with a harmful legacy-guidance condition reducing scores and a corrected condition restoring performance. It did **not** establish that the corrected condition outperformed the no-guidance condition. See [docs/research-results.md](docs/research-results.md).

## Privacy

See [docs/privacy-and-publication-boundary.md](docs/privacy-and-publication-boundary.md). If you discover personal data, credentials, or an unsafe publication boundary, do not open a public issue; follow [SECURITY.md](SECURITY.md).

## License

MIT. See [LICENSE](LICENSE).

