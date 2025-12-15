from fastapi import Request, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from app.utils.jwt_handler import decode_token

class JWTBearer(HTTPBearer):
    async def __call__(self, request: Request):
        credentials: HTTPAuthorizationCredentials = await super().__call__(request)

        if not credentials:
            raise HTTPException(status_code=403, detail="Invalid authorization.")

        if credentials.scheme != "Bearer":
            raise HTTPException(status_code=403, detail="Invalid token scheme.")

        if not decode_token(credentials.credentials):
            raise HTTPException(status_code=403, detail="Invalid or expired token.")

        return credentials.credentials


async def get_current_user(token: str = JWTBearer()):
    payload = decode_token(token)

    if not payload:
        raise HTTPException(status_code=403, detail="Invalid or expired token.")

    return {"email": payload}
