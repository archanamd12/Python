def insert_word(main_sent, word, pos):
    word=main_sent.split()
    word.insert(pos - 1, word)
    return " ".join(word)

i=input()
word=input()
pos=int(input())
sentence = insert_word(i,word,pos)
print(sentence) 
