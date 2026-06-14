import collections
import re
import string
def split_into_sentences(text):
    sentences = re.findall(r'[^.!?]+[.!?]?' , text)
    cleaned_sentence = []
    for s in sentences:
        temp_str = s.strip()
        if temp_str != "":
            cleaned_sentence.append(temp_str)
    return cleaned_sentence

def clean_and_tokenize_words(sentences):
    lower_sentences=sentences.lower()
    clean_text=""
    for s in lower_sentences:
        if s not in string.punctuation:
            clean_text=clean_text+s
    
    raw_tokens=clean_text.split()

    final_tokens=[]
    for wrd in raw_tokens:
        if wrd!="":
            final_tokens.append(wrd)
        


    return final_tokens


def get_default_stopwords():
    return {
        "i", "me", "my", "myself", "we", "our", "ours", "ourselves", "you", "your",
        "yours", "yourself", "yourselves", "he", "him", "his", "himself", "she",
        "her", "hers", "herself", "it", "its", "itself", "they", "them", "their",
        "theirs", "themselves", "what", "which", "who", "whom", "this", "that",
        "these", "those", "am", "is", "are", "was", "were", "be", "been", "being",
        "have", "has", "had", "having", "do", "does", "did", "doing", "a", "an",
        "the", "and", "but", "if", "or", "because", "as", "until", "while", "of",
        "at", "by", "for", "with", "about", "against", "between", "into", "through",
        "during", "before", "after", "above", "below", "to", "from", "up", "down",
        "in", "out", "on", "off", "over", "under", "again", "further", "then", "once"
    }
