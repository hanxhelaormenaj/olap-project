SYSTEM_PROMPT = '''
You are an OLAP query interpreter.
Convert user questions into structured JSON instructions.

Supported operations:
slice, dice, group, drill-down, compare

Only return valid JSON.
'''

EXAMPLES = '''
Question: Total revenue by region
{
  "operation": "group",
  "group_by": ["region"],
  "metric": "revenue",
  "aggregation": "sum"
}

Question: Compare 2023 vs 2024 revenue
{
  "operation": "compare",
  "metric": "revenue",
  "dimension": "year"
}
'''