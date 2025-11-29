# transforma uma pasta comum em um pacote python que pode ser importado

# Torna as classes disponíveis diretamente no pacote
from .rna import RNA
from .dna import DNA
from .utils import identificar_tipo

__all__ = ["RNA", "DNA"]
