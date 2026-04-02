from passlib.context import CryptContext

pwd_context = CryptContext(
    schemes=["argon2"], deprecated="auto"
)  # Define o contexto de criptografia usando argon2, que é um algoritmo de hashing seguro para senhas.


def hash_password(password: str) -> str:
    return pwd_context.hash(
        password
    )  # Recebe uma senha em texto e retorna a versão hash da senha.


def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(
        plain_password, hashed_password
    )  # Recebe uma senha em texto e um hash de senha, e verifica se a senha corresponde ao hash, retornando True ou False.
