from text_processor import clean_and_tokenize_words

def score_sentences(sentences,freq,stopWords):
    Scores={}
    for index,sen in enumerate(sentences):
        words=clean_and_tokenize_words(sen)
        score=0.0
        for i in words:
            if i not in stopWords:
                score+=freq.get(i,0.0)
        
        Scores[index]=score
    return Scores