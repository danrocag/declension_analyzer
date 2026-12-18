from analyze import analyze_article
import requests
import argparse
import json

def analyze_wikipedia(title):
    headers = {'User-agent': 'Mozilla/5.0'}
    r = requests.get(f'https://de.wikipedia.org/w/api.php?action=query&format=json&titles={title}&prop=extracts&explaintext', headers=headers)
    pages = r.json()["query"]["pages"]
    for page in pages:
        article = pages[page]["extract"]
        analysis = analyze.analyze_article(article, title)
        return analysis

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("title", help="Title of the German Wikipedia article to be analyzed")
    args = parser.parse_args()
    analysis = analyze_wikipedia(args.title)
    print(json.dumps(analysis))