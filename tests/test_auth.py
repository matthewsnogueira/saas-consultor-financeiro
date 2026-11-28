from datetime import datetime, timedelta, timezone

from jose import jwt

from app.utils.security import SECRET_KEY, ALGORITHM


def test_token_com_identificador_nao_numerico_retorna_401(client):
    token = jwt.encode(
        {
            "sub": "abc",
            "exp": datetime.now(timezone.utc) + timedelta(minutes=5),
        },
        SECRET_KEY,
        algorithm=ALGORITHM,
    )

    response = client.get(
        "/users/me",
        headers={"Authorization": f"Bearer {token}"},
    )

    assert response.status_code == 401

def test_token_expirado_retorna_401(client):
    token = jwt.encode(
        {
            "sub": "1",
            "exp": datetime.now(timezone.utc) - timedelta(minutes=5),
        },
        SECRET_KEY,
        algorithm=ALGORITHM,
    )

    response = client.get(
        "/users/me",
        headers={"Authorization": f"Bearer {token}"},
    )

    assert response.status_code == 401

def test_token_com_assinatura_invalida_retorna_401(client):
    token = jwt.encode(
        {
            "sub": "1",
            "exp": datetime.now(timezone.utc) + timedelta(minutes=5),
        },
        "chave-incorreta-para-teste",
        algorithm=ALGORITHM,
    )

    response = client.get(
        "/users/me",
        headers={"Authorization": f"Bearer {token}"},
    )

    assert response.status_code == 401
def test_acesso_sem_token_retorna_erro(client):
    response = client.get("/users/me")

    assert response.status_code == 401
def test_usuario_autenticado_acessa_proprio_perfil(client, ana):
    response = client.get("/users/me", headers=ana)

    assert response.status_code == 200

    dados = response.json()

    assert dados["name"] == "Ana Teste"
    assert dados["email"] == "ana@exemplo.com"
    assert "hashed_password" not in dados
    assert "password" not in dados
def test_token_de_usuario_inexistente_retorna_401(client):
    token = jwt.encode(
        {
            "sub": "999999",
            "exp": datetime.now(timezone.utc) + timedelta(minutes=5),
        },
        SECRET_KEY,
        algorithm=ALGORITHM,
    )

    response = client.get(
        "/users/me",
        headers={"Authorization": f"Bearer {token}"},
    )

    assert response.status_code == 401
def test_login_com_senha_incorreta_retorna_401(client, ana):
    response = client.post(
        "/users/login",
        json={
            "email": "ana@exemplo.com",
            "password": "senha-errada",
        },
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "Email ou senha incorretos"
def test_login_com_credenciais_corretas_retorna_token(client, ana):
    response = client.post(
        "/users/login",
        json={
            "email": "ana@exemplo.com",
            "password": "senha-de-teste-123",
        },
    )

    assert response.status_code == 200

    dados = response.json()

    assert "access_token" in dados
    assert dados["token_type"] == "bearer"
    assert len(dados["access_token"]) > 0
def test_cadastro_com_email_duplicado_retorna_400(client, ana):
    response = client.post(
        "/users/",
        json={
            "name": "Ana Duplicada",
            "email": "ana@exemplo.com",
            "password": "outra-senha-123",
        },
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "Email já cadastrado"
def test_cadastro_nao_expoe_senha(client):
    response = client.post(
        "/users/",
        json={
            "name": "Carlos Teste",
            "email": "carlos@exemplo.com",
            "password": "senha-segura-123",
        },
    )

    assert response.status_code in (200, 201)

    dados = response.json()

    assert "password" not in dados
    assert "hashed_password" not in dados
    assert dados["name"] == "Carlos Teste"
    assert dados["email"] == "carlos@exemplo.com"
def test_cadastro_com_nome_vazio_retorna_422(client):
    response = client.post(
        "/users/",
        json={
            "name": "",
            "email": "teste@exemplo.com",
            "password": "senha-segura-123",
        },
    )

    assert response.status_code == 422
def test_cadastro_com_nome_apenas_espacos_retorna_422(client):
    response = client.post(
        "/users/",
        json={
            "name": "   ",
            "email": "espacos@exemplo.com",
            "password": "senha-segura-123",
        },
    )

    assert response.status_code == 422