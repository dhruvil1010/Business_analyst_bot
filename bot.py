from google import genai
from newspaper import Article
import requests
import os

API_KEY = os.environ["CSE_API_KEY"]
SEARCH_ENGINE_ID = os.environ["SEARCH_ENGINE_ID"]

client = genai.Client()

def google_search(query):
    url = "https://www.googleapis.com/customsearch/v1"
    params = {
        "key": API_KEY,
        "cx": SEARCH_ENGINE_ID,
        "q": query,
        "num": 5
    }
    response = requests.get(url, params = params)
    if response.status_code == 200:
        results = response.json()
        links = []
        titles = []
        sitenames = []
        for item  in results.get("items", []):
            links.append(item['link'])
            titles.append(item['title'])
            sitenames.append(item['displayLink'])
        return links, titles, sitenames

    else:
        print("Error: " + response.status_code, response.text)

def extract_article_text(url):
    try:
        article = Article(url)
        article.download()
        article.parse()
        return article.text
    except Exception as e:
        print(f"Error extracting {url}: {e}")
        return ""

def synthesize_text(texts):
    combined = "\n\n===Next Article===\n\n".join(texts)

    prompt = f"""Summarise the following articles into a summary of bullet points so that it is easy to understand. 
                There are a total of five articles below each article is seperated by the keyword "===Next Article===".
                You have to cross verify the key points of each article with all the other articles and exclude the points
                of conflict in the final summary. Also cite the summary with what articles part are you taking. Just add the 
                number of the article you are cititng , no need to use a "Article i, j, k" format instead just use a "i,j,k" format
                Your main goal is to tell what the RICE model is and how is it fundamentally different from the KANO model 
                from the below articles
                Articles: 
                {combined}"""

    response = client.models.generate_content(
        model = "gemini-2.5-flash", contents = prompt
    )

    return response.text

def main():
    query = "What is RICE scoring model? and how is it fundamentally different from KANO model"
    results, titles, sites = google_search(query)

    all_texts = []
    for r in results:
        print(f"Fetching: {r}")
        text = extract_article_text(r)
        if text:
            all_texts.append(text)
    
    synthesis = synthesize_text(all_texts)
    print("\n======= SYNTHESIZED SUMMARY IS STORED IN output.md ===========")
    with open("output.md", "w") as file:
        file.write(synthesis)
        file.write("\n\n ### Citations: \n")
        for i in range(len(titles)):
            file.write(f"{i + 1}. {titles[i]}, {sites[i]} \n Link: {results[i]} \n")
if __name__ == "__main__":
    main()
