# noinspection PyTypeChecker
def normalizar_cnpj(cnpj: str) -> str:
    return "".join(filter(str.isdigit, cnpj))
