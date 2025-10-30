from DNAToolkit import *
from utilities import colored
import random

rndDNAStr = ''.join([random.choice(Nucleotides) for nuc in range(50)])

DNAStr = validateSeq(rndDNAStr)

print(f'\nSequence: {colored(DNAStr)}\n')
print(f'[1] + Sequence Length: {len(DNAStr)}\n')
print(colored(f'[2] + Nucleotide Frequency {countNucFrequency(DNAStr)}\n'))
print(f'[3] + DNA/RNA Transcription: {colored(transcription(DNAStr))}\n')
print(f'[4] + Complement: {complement(DNAStr)}\n')
print(f'[5] + Reverse: {reverse(DNAStr)}\n')
print(f"DNA String + Complement:\n5' {colored(DNAStr)} 3' ")
print(f"   {''.join(['|' for c in range(len(DNAStr))])}")
print(f"3' {colored(complement(DNAStr))} 5'\n")
print(f"5' {colored(reverseComplement(DNAStr))} 3' [Reverse Complement]\n")

print(f"[6] + GC Content {gc_content(DNAStr)}%\n")
print(f"[7] + GC Content in Subsection k=5: {gc_content_subsec(DNAStr,k=5)}")
print(f"[8] Aminoacids Sequence from DNA: {translate_seq(DNAStr, 0)}\n")
print(f"[9] Codon Frequency (L): {codon_usage(DNAStr, 'L')}\n")
print(f"[10] Reading frames\n")
for frame in gen_reading_frames(DNAStr):
    print(frame)