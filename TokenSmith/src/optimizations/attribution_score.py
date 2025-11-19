#OPTIMIZATION 2 - attribution score for response

import spacy

nlp_model = spacy.load("en_core_web_sm")
stopwords = set([
    "the", "is", "at", "which", "on", "for", "a", "an", "and", "or", "in", 
    "to", "of", "by", "with", "that", "this", "it", "as", "are", "was", "what"
])

def tokenize(text):
    # function to tokenize answer and RAG chunks
    # using only relevant tokens through spacy model for lemmatization and POS tagging

    nlp_text = nlp_model(text)
    return [
        token.lemma_ for token in nlp_text
        if (token.pos_ in {"NOUN", "PROPN", "NUM"} and token.text not in stopwords)
    ]

def calc_attribution_score(ranked_chunks, ans):
    # function to calculate similarity between answer and RAG chunks

    rag_tokens = set()
    for chunk in ranked_chunks:
        rag_tokens.update(tokenize(chunk))

    ans_tokens = set(tokenize(ans))

    similar_tokens = [token for token in ans_tokens if token in rag_tokens]
    
    # not using raw percentage score for now
    raw_attr_score = len(similar_tokens) / len(ans_tokens) 

    # using a threshold system instead based on count of similar_tokens: 0-5, 6-10, 11-15, 16-20, >20

    thresholded_attr_score = 0

    if len(similar_tokens) in range(0, 6):
        thresholded_attr_score = 1
    elif len(similar_tokens) in range(6, 11):
        thresholded_attr_score = 2
    elif len(similar_tokens) in range(11, 16):
        thresholded_attr_score = 3
    elif len(similar_tokens) in range(16, 21):
        thresholded_attr_score = 4
    else:
        thresholded_attr_score = 5
    
    return thresholded_attr_score