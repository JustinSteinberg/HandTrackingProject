## === Read data from the file (FASTA Formatted file)

def readFile(filePath):
    """Reading a file and returning a list of lines"""
    with open(filePath,'r') as f:
        return [l.strip() for l in f.readlines()]

def gc_content(seq):
    """ GC Content in DNA or RNA"""
    return round(((seq.count("C") + seq.count("G"))/ len(seq)) * 100, 3)

#Storing file contents in a list
FASTAFile = readFile("test_data/gc_content.txt")

print(FASTAFile)

FASTADict = {}

FASTAlabel = ""

#Converting FASTA file data into a dictionary
for line in FASTAFile:
    if '>' in line:
        FASTAlabel = line
        FASTADict[FASTAlabel] = ""
    else:
        FASTADict[FASTAlabel] += line
        
print(FASTADict)

RESULTDict = {key: gc_content(value) for (key, value) in FASTADict.items()}

print(RESULTDict)

Max_GC_Key = max(RESULTDict, key=RESULTDict.get)
print(f"{Max_GC_Key[1:]}\n{RESULTDict[Max_GC_Key]}")

## === Clean/Prepare the data (Format for ease of use with our gc content function)
## === Run needed operation on the data (pass the data to our gc_content function)
## === Collect results (Rosalind submission)