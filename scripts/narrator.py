import os
import json
from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def extract_text(response):
    content = response.text
    return content if content else "No response generated."

def generate_insights(profile: dict, sample_rows: str) -> str:
    prompt = f"""You are a data analyst reviewing a dataset for a colleague. Based on this automated profile and sample rows, write a concise, plain-English summary covering:
1. What this dataset appears to be about
2. Data quality issues worth fixing (missing data, likely duplicate categories like inconsistent capitalization, actual duplicate rows)
3. One or two interesting things worth investigating further

Keep it under 200 words, use plain language, no jargon.

Profile:
{json.dumps(profile, indent=2)}

Sample rows:
{sample_rows}

Summary:"""

    response = client.models.generate_content(model="gemini-flash-latest", contents=prompt)
    return extract_text(response)

if __name__ == "__main__":
    import pandas as pd
    from profiler import profile_dataframe

    test_df = pd.DataFrame({
        "name": ["Alice", "Bob", None, "Alice"],
        "age": [25, None, 30, 25],
        "city": ["Delhi", "Mumbai", "delhi", "Delhi"]
    })
    profile = profile_dataframe(test_df)
    sample = test_df.head(10).to_string()
    print(generate_insights(profile, sample))