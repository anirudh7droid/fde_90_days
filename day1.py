def word_count(text:str)->dict[str,int]:
    count={}
    for word in text.lower().split():
        count[word]=count.get(word,0) + 1
    return count

print (word_count("the cat ate the dog in the hotel"))