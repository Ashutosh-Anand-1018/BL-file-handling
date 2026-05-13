#Question-1
# To find the most common words in English language

from collections import Counter

"""
def most_common_words(filename, n):
    with open(filename, 'r') as f:
        text = f.read()
        words= text.split()
    word_count = Counter()
    for word in words:
        if word.isalpha():  # Check if the word is a valid word (contains only letters)
            word_count[word] += 1
    return word_count.most_common(n)

print(most_common_words('C:\\Users\\ashut\\OneDrive\\Desktop\\BL-fileHandling\\BL-file-handling\\data-files\\obama_speech.txt', 5))
"""

#Question-2
# Code to display top 10 most frequent words in obama, donald trump, melina and michelle obama speeches
# In order to find most frequent words in the speeches, just replace the current file name with desried one.

"""
def most_frequent_words(filename, n):
    with open(filename, 'r') as f:
        text = f.read()
        words = text.split()
    word_count = Counter()
    for word in words:
        if word.isalpha():
            word_count[word] += 1
    return word_count.most_common(n)

most_frequent_words = most_frequent_words('C:\\Users\\ashut\\OneDrive\\Desktop\\BL-fileHandling\\BL-file-handling\\data-files\\obama_speech.txt', 10)
print("Most frequnt word in the speech are")
for i in most_frequent_words:
    print(i[0], end = ", ")
"""

#Question-2
# Similarity between michelle and melina speech after removal of stop words

"""
def check_similarity(speech_list1, speech_list2):
    set1 = set(speech_list1)
    set2 = set(speech_list2)
    similar_words = set1 & set2
    return similar_words

def clean_speech(filename):
    stop_words = ['i', 'me', 'my', 'myself', 'we', 'our', 'ours', 'ourselves', 'you', "you're", "you've", "you'll", "you'd", 'your', 'yours', 'yourself', 'yourselves', 'he', 'him', 'his', 'himself', 'she', "she's", 'her', 'hers', 'herself', 'it', "it's", 'its', 'itself', 'they', 'them', 'their', 'theirs', 'themselves', 'what', 'which', 'who', 'whom', 'this', 'that', "that'll", 'these', 'those', 'am', 'is', 'are', 'was', 'were', 'be', 'been', 'being', 'have', 'has', 'had', 'having', 'do', 'does', 'did', 'doing', 'a', 'an', 'the', 'and', 'but', 'if', 'or', 'because', 'as', 'until', 'while', 'of', 'at', 'by', 'for', 'with', 'about', 'against', 'between', 'into', 'through', 'during', 'before', 'after', 'above', 'below', 'to', 'from', 'up',
              'down', 'in', 'out', 'on', 'off', 'over', 'under', 'again', 'further', 'then', 'once', 'here', 'there', 'when', 'where', 'why', 'how', 'all', 'any', 'both', 'each', 'few', 'more', 'most', 'other', 'some', 'such', 'no', 'nor', 'not', 'only', 'own', 'same', 'so', 'than', 'too', 'very', 's', 't', 'can', 'will', 'just', 'don', "don't", 'should', "should've", 'now', 'd', 'll', 'm', 'o', 're', 've', 'y', 'ain', 'aren', "aren't", 'couldn', "couldn't", 'didn', "didn't", 'doesn', "doesn't", 'hadn', "hadn't", 'hasn', "hasn't", 'haven', "haven't", 'isn', "isn't", 'ma', 'mightn', "mightn't", 'mustn', "mustn't", 'needn', "needn't", 'shan', "shan't", 'shouldn', "shouldn't", 'wasn', "wasn't", 'weren', "weren't", 'won', "won't", 'wouldn', "wouldn't"]
    with open(filename, 'r') as f:
        text = f.read()
        words = text.split()
    clean_speech = []

    #checks if the word is a stop word or not. To avoid case sensitive words, every word has been made lower case
    for word in words:
        if word.isalpha():
            if word.lower() not in stop_words and word.lower() not in clean_speech:
                clean_speech.append(word.lower())
    return clean_speech

melina_speech = clean_speech('BL-file-handling\data-files\melina_trump_speech.txt')
michelle_speech = clean_speech('BL-file-handling\data-files\michelle_obama_speech.txt')

similar_words = check_similarity(melina_speech, michelle_speech)
print("Similar words between Melina and Michelle speeches:")
print(similar_words)
"""

#Question -3
# TO find most repeated words in romio juliet txt file

"""
def most_repeated_words(filename, n):
    with open(filename, 'r') as f:
        text = f.read()
        words = text.split()
    word_count = Counter()
    for word in words:
        if word.isalpha():
            word_count[word] += 1
    return word_count.most_common(n)

most_repeated_words = most_repeated_words('C:\\Users\\ashut\\OneDrive\\Desktop\\BL-fileHandling\\BL-file-handling\\data-files\\romeo_and_juliet.txt', 10)
print("Most repeated word in the speech are")
for i in most_repeated_words:
    print(i[0], end = ", ")
"""

#Question-4
# To count number of lines in the file with Python or python

import csv

"""
with open('BL-file-handling\data-files\hacker_news.csv') as f:
    csv_reader =  csv.reader(f, delimiter=",")
    line_count = 0
    for row in csv_reader:
        for field in row:
            if 'python' in field or 'Python' in field:
                line_count += 1
    print(f'Number of lines with python or Python:  {line_count}')
"""

# To count number of lines with Javascript or JavaScript or javascript
with open('BL-file-handling\data-files\hacker_news.csv') as f:
    csv_reader =  csv.reader(f, delimiter=",")
    line_count = 0
    for row in csv_reader:
        for field in row:
            if 'javascript' in field or 'JavaScript' in field or 'Javascript':
                line_count += 1
    print(f'Number of lines with JavaScript or javascript or JavaScript:  {line_count}')