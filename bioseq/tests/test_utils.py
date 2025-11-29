from bioseq.utils import identificar_tipo

def test_identificar_dna():
    assert identificar_tipo("ATCG") == "DNA"

def test_identificar_rna():
    assert identificar_tipo("AUCG") == "RNA"

def test_identificar_invalido_misto():
    assert identificar_tipo("ATUG") == "Sequência inválida: não pode conter T e U ao mesmo tempo."

def test_identificar_caractere_invalido():
    assert identificar_tipo("AXTG") == "Sequência inválida: use apenas A, T, C, G ou U."
