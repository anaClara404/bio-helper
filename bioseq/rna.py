'''
classe RNA é um molde que define:
    1. variáveis internas (atributos)
    2. funções internas (métodos, como transcrever, complementar...)
    3. como os objetos dessa classe se comportam (sequências de RNA)
'''

# representa objetos do tipo RNA
class RNA:
    # construtor da classe executado sempre que um novo objeto é criado
    def __init__(self, sequence: str):
        self.sequence = sequence.upper()
        if not all(base in "AUCG" for base in self.sequence):
            raise ValueError("Sequência de RNA inválida. Use apenas A, U, C e G.")
        
    # validação da seq
    def is_valida(self) -> bool:
        return all(base in "AUCG" for base in self.sequence)
    
    # retorna complemento
    def complementar(self) -> str:
        pares = str.maketrans("AUCG", "UAGC")
        return self.sequence.translate(pares)
    
    # retorna a composição
    def composicao(self) -> dict:
        return {base: self.sequence.count(base) for base in "AUCG"}
    
    # retorna reverso
    def reverso(self) -> str:
        return self.sequence[::-1]

    # retorna complementar
    def reverso_complementar(self) -> str:
        return self.complementar()[::-1]
    
    # transcreve RNA -> DNA
    def para_dna(self) -> str:
        return self.sequence.replace("U", "T")
    
    # cálculo do GC
    def gc_content(self) -> float:
        gc = self.sequence.count("G") + self.sequence.count("C")
        return (gc / len(self.sequence)) * 100

    # extração de subseq
    def subseq(self, inicio: int, fim: int) -> str:
        return self.sequence[inicio:fim]
    
    # salvar seq em arq FASTA
    def to_fasta(self, header="sequence") -> str:
        return f">{header}\n{self.sequence}"
    
    # diz ao python como representar o objeto rna
    def __repr__(self):
        return f"<RNA seq={self.sequence}>"



