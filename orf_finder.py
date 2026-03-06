# ORF Finder Project

def clean_sequence(seq):
    return seq.upper().replace(" ", "")


def find_orfs(sequence):

    start_codon = "ATG"
    stop_codons = ["TAA", "TAG", "TGA"]

    orfs = []

    for frame in range(3):

        for i in range(frame, len(sequence) - 2, 3):

            codon = sequence[i:i+3]

            if codon == start_codon:

                for j in range(i, len(sequence) - 2, 3):

                    stop_codon = sequence[j:j+3]

                    if stop_codon in stop_codons:

                        orf = sequence[i:j+3]

                        orfs.append((i+1, j+3, orf))

                        break

    return orfs


sequence = clean_sequence(input("Enter DNA sequence: "))

orf_list = find_orfs(sequence)

print("\nFound ORFs:")

if not orf_list:
    print("No ORFs found")

else:
    for start, end, seq in orf_list:
        print("Start:", start, "End:", end)
        print("Sequence:", seq)
        print()
