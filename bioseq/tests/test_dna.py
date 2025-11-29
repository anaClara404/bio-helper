from bioseq import DNA, RNA, identificar_tipo

print("\n=== TESTES DNA ===")
dna = DNA("ATGGTTCA")

print("Sequência:", dna.sequence)
print("Validação:", dna.is_valida())
print("Composição:", dna.composicao())
print("Complementar:", dna.complementar())
print("Reverso complementar:", dna.reverso_complementar())
print("Transcrição para RNA:", dna.transcrever())
print("GC%:", dna.gc_content())
print("Subsequência [0:4]:", dna.subseq(0, 4))
print("FASTA:\n", dna.to_fasta("dna_exemplo"))

print("\n=== TESTES RNA ===")
rna = RNA("AUGGCUA")

print("Sequência:", rna.sequence)
print("Validação:", rna.is_valida())
print("Complementar:", rna.complementar())
print("Reverso:", rna.reverso())
print("Reverso complementar:", rna.reverso_complementar())
print("Para DNA:", rna.para_dna())
print("GC%:", rna.gc_content())
print("Subsequência [1:5]:", rna.subseq(1, 5))
print("FASTA:\n", rna.to_fasta("rna_exemplo"))

print("\n=== TESTE IDENTIFICAÇÃO ===")
print(identificar_tipo("AUGC"))
print(identificar_tipo("ATGC"))
print(identificar_tipo("ATUG"))     # inválido
print(identificar_tipo("AXTG"))     # inválido


