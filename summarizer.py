from frequency_analyzer import compute_word_frequencies,normalize_frequencies
from text_processor import split_into_sentences,clean_and_tokenize_words,get_default_stopwords
from sentence_scorer import score_sentences

def summarize(text):
    sentences=split_into_sentences(text)
    tokens=clean_and_tokenize_words(text)
    num_sentences=5
    words=[]
    for i in tokens:
        if i not in get_default_stopwords():
            words.append(i)
    
    wordFreq=compute_word_frequencies(words)
    NrmlFreq=normalize_frequencies(wordFreq)
    scores=score_sentences(sentences,NrmlFreq,get_default_stopwords())
    ranked=sorted(scores.items(),key=lambda x:x[1],reverse=True)

    if(num_sentences>len(sentences)):
        return " ".join(sentences)

    top_indices=[]
    for i in range(num_sentences):
        top_indices.append(ranked[i][0])

    top_indices.sort()
    summary=[]
    for i in top_indices:
        summary.append(sentences[i])
    
    return " ".join(summary)

