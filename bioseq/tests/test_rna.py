import pytest
from bioseq.rna import RNA

def test_criacao_rna_valido():
    rna = RNA("AUCG")
    assert rna.sequence == "AUCG"

def test_criacao_rna_invalido():
    with pytest.raises(ValueError):
        RNA("AUCX")

def test_is_valida():
    assert RNA("AUCG").is_valida() is True
    assert RNA("AUGB").is_valida() is False

def test_complementar():
    rna = RNA("AUCG")
    assert rna.complementar() == "UAGC"

def test_reverso():
    rna = RNA("AUGC")
    assert rna.reverso() == "CGUA"

def test_reverso_complementar():
    rna = RNA("AUGC")
    assert rna.reverso_complementar() == "GCAU"

def test_composicao():
    rna = RNA("AAUCG")
    assert rna.composicao() == {"A": 2, "U": 1, "C": 1, "G": 1}

def test_para_dna():
    rna = RNA("AUGC")
    assert rna.para_dna() == "ATGC"

def test_gc_content():
    assert RNA("GCGC").gc_content() == 100
    assert RNA("AAAA").gc_content() == 0

def test_subseq():
    rna = RNA("AUGCUA")
    assert rna.subseq(1, 4) == "UGC"

def test_to_fasta():
    rna = RNA("AUGC")
    assert rna.to_fasta("rna_exemplo") == ">rna_exemplo\nAUGC"

def test_repr():
    assert repr(RNA("AUGC")) == "<RNA seq=AUGC>"
