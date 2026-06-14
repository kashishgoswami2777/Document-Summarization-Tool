import collections
# Called by the main summary orchestration code.
def compute_word_frequencies(final_tokens):
    freq={}
    for i in final_tokens:
        if i in freq:
            freq[i]+=1
        else:
            freq[i]=1
    return freq


def normalize_frequencies(freq):

    if not freq:
        return {}
    max_freq=max(freq.values())

    for i in freq:
        freq[i]=freq[i]/max_freq
    
    return freq

