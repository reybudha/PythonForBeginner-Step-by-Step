# # Exercise 10:News App in Python
# """
# Daily News Aggregator with Claude Summarization
# -------------------------------------------------
# Fetches news articles by topic using NewsAPI, then uses the Claude API
# to generate a short one-line summary of each article.

# Setup:
#     pip install -r requirements.txt
#     Create a .env file with:
#         NEWS_API_KEY=your_newsapi_key
#         ANTHROPIC_API_KEY=your_anthropic_key

# Run:
#     python news_app.py --topic "artificial intelligence" --count 5
# """

# import os
# import argparse
# import json
# import requests
# import anthropic
# from dotenv import load_dotenv

# load_dotenv()

# NEWS_API_KEY = os.getenv("NEWS_API_KEY")
# NEWS_BASE_URL = "https://newsapi.org/v2/everything"

# client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY from env automatically


# def get_news(topic: str, page_size: int = 5) -> list[dict]:
#     """Fetch articles about a topic from NewsAPI."""
#     params = {
#         "q": topic,
#         "apiKey": NEWS_API_KEY,
#         "language": "en",
#         "sortBy": "publishedAt",
#         "pageSize": page_size,
#     }
#     response = requests.get(NEWS_BASE_URL, params=params, timeout=10)
#     response.raise_for_status()
#     data = response.json()
#     return data.get("articles", [])


# def summarize_with_claude(title: str, description: str) -> str:
#     """Ask Claude for a one-sentence plain-English summary of an article."""
#     text = f"Title: {title}\nDescription: {description or 'No description available.'}"

#     message = client.messages.create(
#         model="claude-sonnet-5",
#         max_tokens=100,
#         system=(
#             "You summarize news articles in exactly one short, plain sentence. "
#             "No preamble, no quotes, just the sentence."
#         ),
#         messages=[{"role": "user", "content": text}],
#     )
#     return message.content[0].text.strip()


# def build_digest(topic: str, count: int = 5) -> list[dict]:
#     """Fetch articles and attach a Claude-generated summary to each."""
#     articles = get_news(topic, count)
#     digest = []

#     for article in articles:
#         try:
#             summary = summarize_with_claude(article["title"], article.get("description"))
#         except Exception as e:
#             summary = f"(Could not summarize: {e})"

#         digest.append({
#             "title": article["title"],
#             "source": article["source"]["name"],
#             "published": article["publishedAt"],
#             "url": article["url"],
#             "summary": summary,
#         })

#     return digest


# def print_digest(topic: str, digest: list[dict]) -> None:
#     print(f"\n{'=' * 60}")
#     print(f"DAILY DIGEST: {topic.upper()}")
#     print(f"{'=' * 60}")
#     for i, item in enumerate(digest, start=1):
#         print(f"\n{i}. {item['title']}")
#         print(f"   Source: {item['source']}  |  Published: {item['published']}")
#         print(f"   Summary: {item['summary']}")
#         print(f"   Link: {item['url']}")


# def save_digest(topic: str, digest: list[dict]) -> str:
#     filename = f"digest_{topic.replace(' ', '_')}.json"
#     with open(filename, "w") as f:
#         json.dump(digest, f, indent=2)
#     return filename


# def main():
#     parser = argparse.ArgumentParser(description="Fetch and summarize daily news by topic.")
#     parser.add_argument("--topic", type=str, default="technology", help="Topic to search for")
#     parser.add_argument("--count", type=int, default=5, help="Number of articles to fetch")
#     parser.add_argument("--save", action="store_true", help="Save digest to a JSON file")
#     args = parser.parse_args()

#     if not NEWS_API_KEY:
#         raise SystemExit("Missing NEWS_API_KEY. Add it to your .env file.")

#     digest = build_digest(args.topic, args.count)
#     print_digest(args.topic, digest)

#     if args.save:
#         filename = save_digest(args.topic, digest)
#         print(f"\nSaved digest to {filename}")


# if __name__ == "__main__":
#     main()