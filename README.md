# From gene to protein: *matK* of *Celosia trigyna*

A short Biopython exercise that follows the central dogma for a plant chloroplast gene: reading a coding sequence, transcribing it to mRNA, translating it to protein and locating the stop codon.

## Data

- **Gene:** *matK* (maturase K), a chloroplast gene widely used for plant DNA barcoding and phylogenetics.
- **Source:** coding sequence of *Celosia trigyna* isolate AC1515, retrieved from NCBI GenBank, accession [PX673800.1](https://www.ncbi.nlm.nih.gov/nuccore/PX673800.1) (CDS location 644..2155).
- **File:** `sequence.txt` (FASTA format, 1,512 bp).

## What the script does

1. Reads the FASTA file with `Bio.SeqIO` and prints basic checks (ID, description, length).
2. Transcribes DNA to mRNA (`Seq.transcribe`).
3. Translates mRNA to protein (`Seq.translate`).
4. Scans the mRNA in frame for stop codons (UAA, UAG, UGA).

## Results

- CDS length: **1,512 bp**, starting with ATG.
- Protein length: **503 amino acids**, followed by a single in-frame stop codon (**UGA** at position 1,510), so the reading frame is complete with no internal stop codons.

Full output: `gene_to_protein_output.txt`.



## Tools

Python · Biopython
