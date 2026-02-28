## Prompt Design Strategy

The LLM is used only to translate natural language into structured OLAP instructions.
All computations are executed deterministically using Pandas.

This ensures:
- Reliability
- Reproducibility
- Alignment with OLAP principles