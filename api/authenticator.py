import os
from typing import Optional
from urllib.parse import urlsplit
import jwt
from jwt import PyJWKClient
from fastapi import Depends, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

auth_url = os.environ["NEON_AUTH_BASE_URL"].rstrip("/")
parsed_url = urlsplit(auth_url)
auth_origin = f"{parsed_url.scheme}://{parsed_url.netloc}"
jwks = PyJWKClient(f"{auth_url}/.well-known/jwks.json")
bearer = HTTPBearer(auto_error=False)


def require_user(
        credentials: Optional[HTTPAuthorizationCredentials] = Depends(bearer)
):
    if not credentials:
        raise HTTPException(status_code=401, detail="Not signed in")
    try:
        key = jwks.get_signing_key_from_jwt(credentials.credentials).key
        return jwt.decode(
            credentials.credentials,
            key,
            algorithms=["EdDSA"],
            issuer=auth_origin,
            audience=auth_origin
        )
    except jwt.PyJWKError as error:
        raise HTTPException(status_code=401, detail="Invalid or expired token") from error