from fastapi import FastAPI, HTTPException
from http import HTTPStatus
from mixcom_business.schemas import (
    ClientScheme,
    ClientSchemeDB,
    ClientSchemeResponse,
    ClientList,
    DeleteMessage,
)

from mixcom_business.functions import normalizar_cnpj

app = FastAPI()

database_fake = []

print("ARQUIVO DO ENDPOINT CARREGADO")


@app.post(
    "/create_client",
    status_code=HTTPStatus.CREATED,
    response_model=ClientSchemeResponse,
    # Está se baseando no modelo do schema para trazer um retorno em json dos dados
)
def create_client(
    client: ClientScheme,
):  # Valida os dados baseado no schema ClientScheme
    client_with_id = ClientSchemeDB(
        **client.model_dump(), id=len(database_fake) + 1
    )

    if any(c.client_cnpj == client.client_cnpj for c in database_fake):
        # Verifica se dentro da lista de objetos database_fake, se no objeto client_cnpj
        # é igual ao client_cnpj que estou mandando como json na requisição
        raise HTTPException(
            status_code=HTTPStatus.CONFLICT,
            detail="CNPJ já cadastrado",
        )
    else:
        database_fake.append(client_with_id)
        print(database_fake)
        return client_with_id
        # É enviado em formato JSON os dados pra aplicação, o FASTAPI retorna
        # como objeto Pydantic, validando os dados baseado no modelo do schema
        # e converte novamente para JSON validado com os tipos de dados


@app.put(
    "/edit_client/{client_id}",
    status_code=HTTPStatus.OK,
    response_model=ClientSchemeResponse,
)
def edit_client(client_id: int, client: ClientScheme):
    if client_id < 1 or client_id > len(database_fake):
        raise HTTPException(
            status_code=HTTPStatus.NOT_FOUND,
            detail="Cliente não encontrado",
        )
    else:
        client_with_id = ClientSchemeDB(**client.model_dump(), id=client_id)
        database_fake[client_id - 1] = client_with_id
        return client_with_id


@app.get("/list_clients", status_code=HTTPStatus.OK, response_model=ClientList)
def list_clients():
    if len(database_fake) <= 0:
        raise HTTPException(
            status_code=HTTPStatus.NOT_FOUND,
            detail="Nenhum cliente foi encontrado",
        )

    return {"clients": database_fake}


@app.get(
    "/list_clients/by-name/{client_name}",
    status_code=HTTPStatus.OK,
    response_model=ClientSchemeResponse,
)
def list_clients_by_name(client_name: str):
    for i in database_fake:
        if i.client_name.casefold() == client_name.casefold():
            return i

    raise HTTPException(
        status_code=HTTPStatus.NOT_FOUND, detail="Cliente não encontrado"
    )


@app.get(
    "/list_clients/by-cnpj/{client_cnpj}",
    status_code=HTTPStatus.OK,
    response_model=ClientSchemeResponse,
)
def list_clients_by_cnpj(client_cnpj: str):
    cnpj_busca = normalizar_cnpj(client_cnpj)
    for i in database_fake:
        if i.client_cnpj == cnpj_busca:
            print("SALVO :", repr(i.client_cnpj))
            print("BUSCA :", repr(cnpj_busca))
            return i

    raise HTTPException(
        status_code=HTTPStatus.NOT_FOUND, detail="Cliente não encontrado"
    )


@app.get(
    "/list_clients/by-system/{client_system}",
    status_code=HTTPStatus.OK,
    response_model=ClientList,
)
def list_clients_by_system(client_system: str):
    database_test = []
    for i in database_fake:
        if i.client_system.casefold() == client_system.casefold():
            test = i
            database_test.append(test)

    if len(database_test) <= 0:
        raise HTTPException(
            status_code=HTTPStatus.NOT_FOUND,
            detail="Não existe nenhum cliente com esse sistema cadastrado",
        )

    return {"clients": database_test}


@app.delete(
    "/delete_client/{client_id}",
    status_code=HTTPStatus.OK,
    response_model=DeleteMessage,
)
def delete_client(client_id: int):
    if client_id < 1 or client_id > len(database_fake):
        raise HTTPException(
            status_code=HTTPStatus.NOT_FOUND,
            detail="Cliente não encontrado",
        )
    else:
        database_fake.pop(client_id - 1)
        return {"message": "Cadastro deletado"}
