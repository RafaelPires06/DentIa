import re

# Motor que sugere tratamento geral
def sugerir_tratamento(texto):
    texto = texto.lower()
    tratamentos = []

    if "caries" in texto or "decay" in texto:
        tratamentos.append("Restauração (obturação)")

    if "root canal" in texto or "endodontic" in texto:
        tratamentos.append("Tratamento endodôntico (canal)")

    if "bone loss" in texto or "periodontal" in texto:
        tratamentos.append("Avaliação periodontal + raspagem")

    if "impacted" in texto:
        tratamentos.append("Avaliar extração")

    if not tratamentos:
        tratamentos.append("Sem alterações significativas. Manter acompanhamento.")

    return tratamentos

# Motor que extrai achados por dente
def sugerir_tratamento_por_dente(achados_texto):
    """
    Recebe texto da IA e retorna um dicionário:
    { "36": "cárie", "46": "extração recomendada", ... }
    """
    dente_dict = {}
    # Regex procura padrões como: tooth 36: caries
    pattern = r"tooth (\d+).*?:\s*(.*)"
    for match in re.finditer(pattern, achados_texto.lower()):
        dente_dict[match.group(1)] = match.group(2)
    return dente_dict
