"""Factory-boy factories para testes."""

import factory
from factory.alchemy import SQLAlchemyModelFactory

from app.auth.models import User, UserRole
from app.core.security import hash_password


class UserFactory(SQLAlchemyModelFactory):
    class Meta:
        model = User

    email = factory.Faker("email")
    full_name = factory.Faker("name", locale="pt_BR")
    hashed_password = factory.LazyFunction(lambda: hash_password("Senha@12345"))
    role = UserRole.cliente
    is_active = True
