#OPTIMIZATION 3 - tiered query enhancer

import nltk
from nltk.corpus import wordnet
import re

class QueryOptimizer:
    def __init__(self, expansion = False, reduction = False, decomposition = False):
        self.stopwords = set([
            "the", "is", "at", "which", "on", "for", "a", "an", "and", "or", "in", 
            "to", "of", "by", "with", "that", "this", "it", "as", "are", "was", "what"
        ])

        nltk.download("wordnet", quiet=True)

        self.expansion = expansion
        self.reduction = reduction
        self.decomposition = decomposition


    def optimize_query(self, question):
        # query is reduced, decomposed, then expanded, based on flags
        # best is to do no reduction, no decomposition, yes expansion

        expanded_queries = self.query_expansion(question)
        final_query = " ".join(expanded_queries)
        
        return final_query

    def synonym_expansion(self, word):
        # helper to expand based on synonyms
        
        synonyms = wordnet.synsets(word)
        lemma = set()
        for synonym in synonyms:
            for l in synonym.lemma_names():
                lemma.add(l.replace("_", " "))

        return list(lemma)[:3]
    
    def query_reduction(self, question):
        # reduce query by removing punctuation and other symbols
        
        words = question.lower().split()
        keywords = [word for word in words if word not in self.stopwords]
        filtered = [re.sub(r"[^a-z0-9]", "", w) for w in keywords]
        return "".join(filtered)
    
    def query_decomposition(self, question):
        # decompose query into parts based on simple "and" or " , "

        parts = re.split(r"\band\b|,", question)
        parts = [p.strip() for p in parts if len(p.strip()) > 0]
        return parts if len(parts) > 0 else [question]


    def query_expansion(self, question):
        # expand query based on each word's synonyms - taking 4 expansions
        
        words = question.lower().split()
        expanded_questions = set([question])

        for i, w in enumerate(words):
            synonyms = self.synonym_expansion(w)
            for s in synonyms:
                words_copy = words.copy()
                words_copy[i] = s
                words_copy_str = " ".join(words_copy)
                expanded_questions.add(words_copy_str)
                if len(expanded_questions) >= 3:
                    return list(expanded_questions)
        
        return list(expanded_questions)

    







    