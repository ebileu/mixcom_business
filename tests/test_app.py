from http import HTTPStatus


def test_list_clients_not_found(client):
    response = client.get("/list_clients")

    assert response.status_code == HTTPStatus.NOT_FOUND
    assert response.json() == {"detail": "Nenhum cliente foi encontrado"}

def test_list_client_by_name_not_found(client):
    response = client.get("/list_clients/by-name/mixcom")

    assert response.status_code == HTTPStatus.NOT_FOUND
    assert response.json() == {"detail": "Cliente não encontrado"}

def test_list_client_by_cnpj_not_found(client):
        response = client.get("/list_clients/by-cnpj/39664530000170")

        assert response.status_code == HTTPStatus.NOT_FOUND
        assert response.json() == {"detail": "Cliente não encontrado"}


def test_list_client_by_system_not_found(client):
    response = client.get("/list_clients/by-system/secullum")

    assert response.status_code == HTTPStatus.NOT_FOUND
    assert response.json() == {
        "detail": "Não existe nenhum cliente com esse sistema cadastrado"
    }


def test_create_client(client):
    response = client.post(
        "/create_client",
        json={
            "client_name": "MIXCOM",
            "client_cnpj": "25003759000159",
            "client_system": "EZPOINT",
            "client_system_version": "FULLGEOCOMPANY",
            "client_num_employees": 100,
            "id": 1,
        },
    )

    assert response.status_code == HTTPStatus.CREATED
    assert response.json() == {
        "client_name": "MIXCOM",
        "client_cnpj": "25.003.759/0001-59",
        "client_system": "EZPOINT",
        "client_system_version": "FULLGEOCOMPANY",
        "client_num_employees": 100,
        "id": 1,
    }


def test_create_client_exists(client):
    response = client.post(
        "/create_client",
        json={
            "client_name": "MIXCOM",
            "client_cnpj": "25003759000159",
            "client_system": "EZPOINT",
            "client_system_version": "FULLGEOCOMPANY",
            "client_num_employees": 100,
            "id": 2,
        },
    )

    assert response.status_code == HTTPStatus.CONFLICT
    assert response.json() == {"detail": "CNPJ já cadastrado"}


def test_list_clients(client):
    response = client.get("/list_clients")

    assert response.status_code == HTTPStatus.OK
    assert response.json() == {
        "clients": [
            {
                "client_name": "MIXCOM",
                "client_cnpj": "25.003.759/0001-59",
                "client_system": "EZPOINT",
                "client_system_version": "FULLGEOCOMPANY",
                "client_num_employees": 100,
                "id": 1,
            }
        ]
    }

def test_list_client_by_name(client):
    response = client.get("/list_clients/by-name/mixcom")

    assert response.status_code == HTTPStatus.OK
    assert response.json() == {
        "client_name": "MIXCOM",
        "client_cnpj": "25.003.759/0001-59",
        "client_system": "EZPOINT",
        "client_system_version": "FULLGEOCOMPANY",
        "client_num_employees": 100,
        "id": 1,
    }

def test_list_client_by_cnpj(client):
    response = client.get("/list_clients/by-cnpj/25003759000159")
    assert response.status_code == HTTPStatus.OK
    assert response.json() == {
        "client_name": "MIXCOM",
        "client_cnpj": "25.003.759/0001-59",
        "client_system": "EZPOINT",
        "client_system_version": "FULLGEOCOMPANY",
        "client_num_employees": 100,
        "id": 1,
    }

def test_list_client_by_system(client):
    response = client.get("/list_clients/by-system/ezpoint")

    assert response.status_code == HTTPStatus.OK
    assert response.json() == {
        "clients": [
            {
                "client_name": "MIXCOM",
                "client_cnpj": "25.003.759/0001-59",
                "client_system": "EZPOINT",
                "client_system_version": "FULLGEOCOMPANY",
                "client_num_employees": 100,
                "id": 1,
            }
       ]
    }


def test_edit_client(client):
    response = client.put(
        "/edit_client/1",
        json={
            "client_name": "SECULLUM",
            "client_cnpj": "25003759000159",
            "client_system": "SECULLUM",
            "client_system_version": "ULTIMATE",
            "client_num_employees": 5,
            "id": 1,
        },
    )

    assert response.status_code == HTTPStatus.OK
    assert response.json() == {
        "client_name": "SECULLUM",
        "client_cnpj": "25.003.759/0001-59",
        "client_system": "SECULLUM",
        "client_system_version": "ULTIMATE",
        "client_num_employees": 5,
        "id": 1,
    }


def test_edit_client_not_found(client):
    response = client.put(
        "/edit_client/2",
        json={
            "client_name": "SECULLUM",
            "client_cnpj": "25003759000159",
            "client_system": "SECULLUM",
            "client_system_version": "ULTIMATE",
            "client_num_employees": 5,
            "id": 2,
        },
    )

    assert response.status_code == HTTPStatus.NOT_FOUND
    assert response.json() == {"detail": "Cliente não encontrado"}


def test_delete_client(client):
    response = client.delete("/delete_client/1")

    assert response.status_code == HTTPStatus.OK
    assert response.json() == {"message": "Cadastro deletado"}


def test_delete_client_not_found(client):
    response = client.delete("/delete_client/2")

    assert response.status_code == HTTPStatus.NOT_FOUND
    assert response.json() == {"detail": "Cliente não encontrado"}
