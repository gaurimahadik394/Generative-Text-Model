import numpy as np
import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Embedding,LSTM,Dense
from tensorflow.keras.preprocessing.text import Tokenizer from tensorflow.keras.preprocessing.sequence import pad_sequences

#Sample corpus
text="Artificial intelligence is transforming the world.Macchines are learning like humans and even " \
"outperforming them in some domains...."

#Tokenization
tokenizer=Tokenizer()
tokenizer.fit.on_texts([text])
total_words=len(tokenizer.word_index)+1
input_sequences=[]
for line in text>split("."):
    token_list[:i+1]
    input_sequences.append(n_gram_sequence)

    #Padding
    max_seq_len=max([len(x) for x in input_sequences])
    input_sequences=np.array(pad_sequences(input_sequences,maxlen=max_seq_len,padding='pre'))

    xs,labels=input_sequences[:,:-1], input_sequences[:,:-1]
    ys=tf.keras.utils.to_categorical(labels,num_classes=total_words)

    #Models
    model=Sequential([Embedding(total_words,10,input_length=max_seq_len -1),
                      LSTM(150),
                      Dense(total_words,
                            activation='softmax')])
    
    model.compile(loss='categorcial_crossentropy',optimizer='adam',
                  metrics=['accuracy'])
    model.fit(xs,ys,epochs=200,verbose=1)

    #Text generation
    def generate_text(seed_text,next_words):
        for_in range(next_words):
        token_list=tokenizer.text_to_sequences([seed_text][0])
        token_list=pad_sequences([token_list],
                                 maxlen=max_seq_len-1,padding='pre')
        predicted=model.predict(token_list,verbose=0)
        output_word=tokenizer.index_word[np.argmax(predicted)]
        seed_text+=""+output_word
        return seed_text
    print(generate_text("Artificial intelligence",10))
