from pydantic import BaseModel, field_validator


# Modelo na qual a aplicação vai utilizar no endpoint para validação dos dados e seus tipos
class ClientScheme(BaseModel):
    client_name: str
    client_cnpj: str
    client_system: str
    client_system_version: str
    client_num_employees: int

    # noinspection PyTypeChecker
    @field_validator("client_cnpj")
    @classmethod
    def validate_cnpj(cls, value: str) -> str:
        return "".join(filter(str.isdigit, value))


class ClientSchemeDB(ClientScheme):
    id: int


class ClientSchemeResponse(BaseModel):
    client_name: str
    client_cnpj: str
    client_system: str
    client_system_version: str
    client_num_employees: int
    id: int

    @field_validator("client_name", "client_system", "client_system_version")
    @classmethod
    def upper_name(cls, value: str) -> str:
        return value.upper()

    @field_validator("client_cnpj")
    @classmethod
    def format_cnpj(cls, value: str) -> str:
        return (
            f"{value[:2]}.{value[2:5]}.{value[5:8]}/{value[8:12]}-{value[12:]}"
        )


class ClientList(BaseModel):
    clients: list[ClientSchemeResponse]


class DeleteMessage(BaseModel):
    message: str
