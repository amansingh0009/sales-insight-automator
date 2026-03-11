import os
import pandas as pd

# Dummy implementation for AI call to Gemini or Llama
API_URL = os.getenv("AI_API_URL")
API_KEY = os.getenv("AI_API_KEY")


def summarize_sales(df: pd.DataFrame) -> str:
    """Generate a summary based on dataframe using an LLM."""
    total_revenue = df["revenue"].sum() if "revenue" in df.columns else None
    best_region = df.groupby("region")["revenue"].sum().idxmax() if "region" in df.columns else None
    best_category = df.groupby("category")["revenue"].sum().idxmax() if "category" in df.columns else None
    trends = "increasing"  # placeholder

    prompt = (
        f"You are a sales analyst. Here is the data summary:\n"
        f"Total Revenue: {total_revenue}\n"
        f"Best Region: {best_region}\n"
        f"Best Category: {best_category}\n"
        f"Trends: {trends}\n"
        "Provide key executive insights in a professional tone."
    )

    # For production, call the real AI API
    # Here we just echo the prompt as a stub.
    return prompt


# alias used by main

def generate_summary(df: pd.DataFrame) -> str:
    return summarize_sales(df)
