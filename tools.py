# tools.py

import wikipedia

def wiki_search(query):
    try:
        return wikipedia.summary(query, sentences=5)
    except:
        return "No information found."