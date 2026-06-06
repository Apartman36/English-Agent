"""Prototype helper for exporting Phoenix spans.

This script is not part of the English-Agent CLI. It is preserved as a sanitized
experiment because earlier work used it to inspect Phoenix traces.
"""

import os

from phoenix.client import Client


def main() -> None:
    endpoint = os.getenv("PHOENIX_ENDPOINT")
    if not endpoint:
        raise RuntimeError("Set PHOENIX_ENDPOINT before running this experiment.")

    client = Client(endpoint=endpoint)
    df = client.spans.get_spans_dataframe(project_name=os.getenv("PHOENIX_PROJECT", "default"))

    print("Columns:", df.columns.tolist())
    print("Total spans:", len(df))
    print(df.head())

    df.to_csv("all_spans.csv", index=False)

    if "input.value" in df.columns and "output.value" in df.columns:
        queries = df[["input.value", "output.value"]].dropna(subset=["input.value"])
        queries.to_csv("user_queries.csv", index=False)
        print(f"Found {len(queries)} rows with input.value")


if __name__ == "__main__":
    main()
