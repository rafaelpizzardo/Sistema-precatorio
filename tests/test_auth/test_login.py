"""Testes de autenticação."""

import pytest
from httpx import AsyncClient

from tests.factories import UserFactory


@pytest.mark.asyncio
async def test_login_sucesso(client: AsyncClient, db):
    UserFactory._meta.sqlalchemy_session = db
    user = UserFactory(email="teste@kuara.com.br")
    db.add(user)
    await db.flush()

    response = await client.post(
        "/auth/login",
        json={"email": "teste@kuara.com.br", "password": "Senha@12345"},
    )
    assert response.status_code == 200
    assert "access_token" in response.json()


@pytest.mark.asyncio
async def test_login_senha_errada(client: AsyncClient, db):
    UserFactory._meta.sqlalchemy_session = db
    user = UserFactory(email="outro@kuara.com.br")
    db.add(user)
    await db.flush()

    response = await client.post(
        "/auth/login",
        json={"email": "outro@kuara.com.br", "password": "senha_errada"},
    )
    assert response.status_code == 401
