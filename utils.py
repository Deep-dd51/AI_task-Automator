# utils.py

import os
import requests
from dotenv import load_dotenv
import openai

# Load environment variables
load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")
SERP_API_KEY = os.getenv("SERPAPI_KEY")

def fetch_google_content(topic):
    """
    Use SerpAPI to get top Google result snippet for a topic.
    """
    try:
        params = {
            "engine": "google",
            "q": topic,
            "api_key": SERP_API_KEY,
        }
        res = requests.get("https://serpapi.com/search", params=params)
        data = res.json()

        if "error" in data:
            return f"❌ SerpAPI error: {data['error']}"

        # Extract snippets from organic results
        organic_results = data.get("organic_results", [])
        text_content = ""

        for result in organic_results:
            snippet = result.get("snippet")
            if snippet:
                text_content += snippet + "\n"

        return text_content if text_content.strip() else "❌ No content found in Google search results."

    except Exception as e:
        return f"❌ Error fetching from SerpAPI: {str(e)}"

def summarize_text_with_gpt(text, topic):
    """
    Summarize raw text using GPT-4o-mini model.
    """
    try:
        response = openai.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a helpful assistant that summarizes educational topics for students."},
                {"role": "user", "content": f"Summarize this topic for a student: {topic}\n\n{text}"}
            ],
            temperature=0.7,
            max_tokens=500
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"❌ OpenAI summarization failed: {str(e)}"

def format_notes(topic, summary_text):
    """
    Add a formatted header to the notes output.
    """
    return f"""# 📘 Summarized Notes on {topic.title()}

{summary_text}
"""

def search_and_summarize(topic):
    """
    Perform search and summarization.
    """
    raw = fetch_google_content(topic)
    if raw.startswith("❌"):
        return raw
    summary = summarize_text_with_gpt(raw, topic)
    return format_notes(topic, summary)
