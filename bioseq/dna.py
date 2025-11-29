'''
classe DNA é um molde que define:
    1. variáveis internas (atributos)
    2. funções internas (métodos, como transcrever, complementar...)
    3. como os objetos dessa classe se comportam (sequências de DNA)
'''
# representa objetos do tipo DNA
class DNA:
    # construtor da classe executado sempre que um novo objeto é criado (ex.: dna = DNA("ATGC"))
    def __init__(self, sequence: str):
        self.sequence = sequence.upper()    # armazena a sequência em letras maiúsculas
        if not all(base in "ATCG" for base in self.sequence):   # retorna erro se pelo menos uma base for diferente de 'A', 'T', 'C', ou 'G'
            raise ValueError("Sequência de DNA inválida. Use apenas A, T, C e G.")
        
    # func própria para validação da seq de dna    
    def is_valida(self) -> bool:
        return all(base in "ATCG" for base in self.sequence)

    def transcrever(self) -> str:
        # transcreve DNA em RNA (T -> U)
        return self.sequence.replace("T", "U")
    
    # retorna seq reversa
    def reverso(self) -> str:
        return self.sequence[::-1]

    def complementar(self) -> str:
        # retorna a fita complementar do DNA
        pares = str.maketrans("ATCG", "TAGC")
        return self.sequence.translate(pares)

    def reverso_complementar(self) -> str:
        # retorna a fita complementar reversa
        return self.complementar()[::-1]

    def composicao(self) -> dict:
        # conta a frequência de cada base
        return {base: self.sequence.count(base) for base in "ATCG"}
    
    # retorna o comprimento da sequência que o usuário digitar.
    def comprimento(self) -> int:
        return len(self.sequence)
    
    #calculo do GC
    def gc_content(self) -> float:
        gc = self.sequence.count("G") + self.sequence.count("C")
        return (gc / len(self.sequence)) * 100

    # extração de subseq
    def subseq(self, inicio: int, fim: int) -> str:
        return self.sequence[inicio:fim]
    
    # salvar seq em arq FASTA
    def to_fasta(self, header="sequence") -> str:
        return f">{header}\n{self.sequence}"
    
    # comparação entre seqs pela distância de hamming
    def hamming(self, other: "DNA") -> int:
        if len(self.sequence) != len(other.sequence):
            raise ValueError("As sequências devem ter o mesmo comprimento.")
        return sum(a != b for a, b in zip(self.sequence, other.sequence))

    # diz ao python como representar o objeto dna
    def __repr__(self):
        return f"<DNA seq={self.sequence}>"
