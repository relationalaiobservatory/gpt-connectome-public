# Successor-continuity experiment: public summary

## Design

- Two target models
- Three conditions
- Twelve independent runs per model and condition
- Seventy-two target responses
- Blind scoring by a primary scorer and an agreement scorer
- Fully synthetic cases
- Private answers, score keys, raw API responses, opaque packet-to-condition mappings, and per-run condition assignments withheld from this repository

## Primary analysis

Mean total scores:

| Target model | A | B | C |
|---|---:|---:|---:|
| GPT-6.2 Sol | 76.000 | 75.083 | 76.667 |
| GPT-6.2 Astra | 77.500 | 76.417 | 77.500 |

Planned contrasts from the fixed analysis:

| Contrast | Mean difference | 95% CI | Holm-adjusted p |
|---|---:|---:|---:|
| C − B | +1.333 | [0.487, 2.179] | 0.0105 |
| A − B | +1.000 | [0.326, 1.674] | 0.0111 |
| A − C | −0.333 | [−0.976, 0.309] | 0.2936 |

## Interpretation boundary

The result is consistent with condition B reducing performance and condition C restoring it. The primary analysis does not show that C outperformed A.

The model-by-condition interaction was not detected. Model-specific comparisons did not survive the planned correction.

Inter-rater raw agreement was high, but the preregistered overall reliability decision failed because three kappa thresholds were not met. This limits how strongly the result should be generalized.

This is a synthetic benchmark result, not evidence of subjective emotion, personal identity, or consciousness in an AI system.

