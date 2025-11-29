# func q identifica se a cadeia eh dna ou rna
def identificar_tipo(sequencia: str) -> str:
    sequencia = sequencia.upper()
    validos = set("ATCGU")

    # Validação geral
    if not set(sequencia).issubset(validos):
        return "Sequência inválida: use apenas A, T, C, G ou U."

    # Regras biológicas
    if "T" in sequencia and "U" in sequencia:
        return "Sequência inválida: não pode conter T e U ao mesmo tempo."

    if "U" in sequencia:
        return "RNA"
    else:
        return "DNA"