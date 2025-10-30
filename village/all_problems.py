#import this
from collections import Counter

a = 3
b = 5
print(f"{a}^2 + {b}^2 = {a**2 + b**2}")

wordOneStartPos = 22
wordOneEndPos = 27

wordTwoStartPos = 97
wordTwoEndPos = 102

txtStr="HumptyDumptysatonawallHumptyDumptyhadagreatfallAlltheKingshorsesandalltheKingsmanCouldntputHumptyDumptyinhisplaceagain."
print(
    f'{txtStr[wordOneStartPos:wordOneEndPos + 1]} {txtStr[wordTwoStartPos:wordTwoEndPos+1]}'
)

a = 100
b = 200
sum = 0

for i in range(a,b+1):
    if i % 2 != 0:
        sum += i

#result = sum([x for x in range(a,b+1) if x % 2 != 0])

print(f'Sum: {sum}')

outputFile = []

with open('village/input.txt', 'r') as f:
    outputFile = [line for pos, line in enumerate(
        f.readlines()
    ) if pos % 2 != 0]
    
print(outputFile)

with open('village/out.txt', 'w') as f:
    f.write(''.join([line for line in outputFile]))
    
wordCountDict = {}
txtStr = 'We tried list and we tried dicts also we tried Zen'

for word in txtStr.split(' '):
    if word in wordCountDict:
        wordCountDict[word] += 1
    else:
        wordCountDict[word] = 1
        
for key, value in wordCountDict.items():
    print(key, value)
    
wordCount = Counter(txtStr.split(' '))
print(wordCount)