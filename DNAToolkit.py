import collections
from structures import *

#Check the sequence to validate its a DNA String
def validateSeq(dna_seq):
    tmpseq = dna_seq.upper()
    for nuc in tmpseq:
        if nuc not in Nucleotides:
            return False
    return tmpseq

#count nucleotides
def countNucFrequency(seq):
    tmpFreqDict = {"A": 0, "C": 0, "G":0, "T":0}
    for nuc in seq:
        tmpFreqDict[nuc] += 1
    return tmpFreqDict
    # return dict(collections.Counter(seq))

#DNA -> RNA Transcription
def transcription(seq):
    """ DNA -> RNA Transcription. Replacing Thymine with Uracil"""
    return seq.replace('T','U')

def complement(seq):
    complementStr = ''
    for nuc in seq:
        complementStr = complementStr + DNA_ReverseComplement[nuc]
    return complementStr

def reverse(seq):
    reverseStr = ''
    for nuc in seq:
        reverseStr = nuc + reverseStr
    return reverseStr

def reverseComplement(seq):
    """Swapping Adenine with Thymine and Guanine with Cytosine. Reversing newly generated string."""
    compStr = complement(seq)
    reverseCompStr = reverse(compStr)
    return reverseCompStr

#different method to do same thing
def reverse_complement(seq):
    """Swapping Adenine with Thymine and Guanine with Cytosine. Reversing newly generated string."""
    return ''.join([DNA_ReverseComplement[nuc] for nuc in seq])[::-1]

def fast_reverse_complement(seq):
    """Pythonic code"""
    mapping = str.maketrans('ATCG','TAGC')
    return seq.translate(mapping)[::-1]

def gc_content(seq):
    """ GC Content in DNA or RNA"""
    return round(((seq.count("C") + seq.count("G"))/ len(seq)) * 100)

def gc_content_subsec(seq, k=20):
    """GC content in a DNA/RNA sub-sequence of length k"""
    res = []
    for i in range(0, len(seq)-k+1, k):
        subseq = seq[i:i+k]
        res.append(gc_content(subseq))
    return res

def translate_seq(seq, init_pos=0):
    """Translates DNA sequence into aminoacid sequence"""
    return [DNA_Codons[seq[pos:pos+3]] for pos in range(init_pos, len(seq)-2, 3)]

def codon_usage(seq, aminoacid):
    """Provides the frequency of each codon encoding a given aminoacid in DNA sequence"""
    tmpList = []
    for i in range(0,len(seq)-2, 3):
        if DNA_Codons[seq[i:i+3]] == aminoacid:
            tmpList.append(seq[i:i+3])
        
    freqDict = dict(collections.Counter(tmpList)) ##Builds a statistics dictionary
    totalWeight= sum(freqDict.values())
    for seq in freqDict:
        freqDict[seq] = round(freqDict[seq]/totalWeight,2)
    return freqDict

def gen_reading_frames(seq):
    frame = []
    
    frame.append(translate_seq(seq, 0))
    frame.append(translate_seq(seq, 1))
    frame.append(translate_seq(seq, 2))
    frame.append(translate_seq(reverse_complement(seq), 0))
    frame.append(translate_seq(reverse_complement(seq), 1))
    frame.append(translate_seq(reverse_complement(seq), 2))

    return frame

