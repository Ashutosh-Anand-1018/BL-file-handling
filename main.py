#Question-1
#1.i count number of lines and words in obama speech
#Since the same logic can be applied to all the files, Simply replace the file name in the code to get the number of lines and words in the other files as well.
"""
def count_lines_and_words(filename):
    with open(filename) as f:
        lines = f.readlines()
        num_of_lines = len(lines)
        num_of_words = 0
        for line in lines:
            words = line.split()
            num_of_words += len(words)
    return num_of_lines, num_of_words

num_of_lines, num_of_words = count_lines_and_words('C:\\Users\\ashut\\OneDrive\\Desktop\\BL-fileHandling\\BL-file-handling\\data-files\\obama_speech.txt')
print(f'Number of lines: {num_of_lines}')
print(f'Number of words: {num_of_words}')
"""

#Question-2
#Read country names from the file and  print most spoken language
"""
import json
from collections import Counter

def most_spoken_languages(filename, n):
    with open(filename, 'r', encoding='utf-8') as f:
        data = json.load(f)
    language_count = Counter()
    for country in data:
        for language in country['languages']:
            language_count[language] += 1

    most_common = language_count.most_common(n)
    for language, count in most_common:
        print(f'{language}: {count}')

print(most_spoken_languages('C:\\Users\\ashut\\OneDrive\\Desktop\\BL-fileHandling\\BL-file-handling\\data-files\\countries_data.json', 10))
print(most_spoken_languages('C:\\Users\\ashut\\OneDrive\\Desktop\\BL-fileHandling\\BL-file-handling\\data-files\\countries_data.json', 3))
"""

#Question-3
#Read country names from the file and  print most populated countries
import json
def most_populated_countries(filename, n):
    with open(filename, 'r', encoding = 'utf-8') as f:
        data = json.load(f)
        population_data = []
        for country in data:
            population_data.append((country['name'], country['population']))
        population_data.sort(key = lambda x: x[1], reverse = True)
    return population_data[:n]

print(most_populated_countries('BL-file-handling\data-files\countries_data.json',10))
print(most_populated_countries('BL-file-handling\data-files\countries_data.json',3))