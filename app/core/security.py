from passlib.context import CryptContext
from jose import jwt
from .config import Settings
from fastapi.security import OAuth2PasswordBearer
from fastapi import Depends, HTTPException
from jose import JWTError

settings = Settings()
oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl="users/login"
)  # Define o esquema de autenticação OAuth2, especificando a URL para obtenção do token de acesso.

pwd_context = CryptContext(
    schemes=["argon2"], deprecated="auto"
)  # Define o contexto de criptografia usando argon2, que é um algoritmo de hashing seguro para senhas.

# Armazenar tokens revogados em memória (em produção, usar Redis ou banco de dados)
revoked_tokens = set()


def hash_password(password: str) -> str:
    return pwd_context.hash(
        password
    )  # Recebe uma senha em texto e retorna a versão hash da senha.


def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(
        plain_password, hashed_password
    )  # Recebe uma senha em texto e um hash de senha, e verifica se a senha corresponde ao hash, retornando True ou False.


def create_access_token(data: dict):
    to_encode = (
        data.copy()
    )  # Cria uma cópia dos dados fornecidos para evitar mutações indesejadas.

    # Token sem expiração - será revogado apenas ao fazer logout

    encoded_jwt = jwt.encode(
        to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM
    )  # Codifica os dados usando a chave secreta e o algoritmo especificados, gerando um token JWT.

    return encoded_jwt


def revoke_token(token: str):
    """Adiciona um token à lista de tokens revogados."""
    revoked_tokens.add(token)


def get_current_user(token: str = Depends(oauth2_scheme)):
    try:
        # Verifica se o token foi revogado
        if token in revoked_tokens:
            raise HTTPException(status_code=401, detail="Token revogado")

        payload = jwt.decode(
            token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM]
        )

        email = payload.get("sub")

        if email is None:
            raise HTTPException(status_code=401, detail="Token inválido")

        return email

    except JWTError:
        raise HTTPException(status_code=401, detail="Token inválido")
