from Bio import SeqIO
from pathlib import Path

#read the fasta file
fasta_file = Path(__file__).with_name("matK_CDS_PX673800.1.fasta")
record = SeqIO.read(fasta_file, "fasta")

#sanity checks
print(f"Record ID: {record.id}")
print()
print(f"Description: {record.description}")
print()
print(f"Sequence length: {len(record.seq)} bp")
print()
print(f"First 60 bases: {record.seq[:60]}")
print()
print(record.seq)

#transcribe the sequence to RNA
mrna = record.seq.transcribe()

print("mRNA Sequence:", mrna)
print()
print()
print(f"First 60 bases of DNA: {record.seq[:60]}")
print()
print(f"First 60 bases of mRNA: {mrna[:60]}")

#translate the mRNA to protein
protein = mrna.translate()

print("Protein Sequence:", protein)
print()
print(f"total number of amino acids: {len(protein)}")

#identify the start and stop codons in the mRNA sequence
stop_codons = {"UAA", "UAG", "UGA"}

mrna_text = str(mrna)
for position in range(0, len(mrna_text), 3):
    codon = mrna_text[position:position + 3]
    if codon in stop_codons:
        print(f"The stop codon is started at base {position + 1}: {codon}")


