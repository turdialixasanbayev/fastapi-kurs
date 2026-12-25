from fastapi import FastAPI, Response, Cookie, HTTPException
from fastapi import status
from secrets import token_urlsafe

app = FastAPI()


@app.post("/login")
def login(response: Response):

    # Demo uchun session token
    session_id = token_urlsafe(32)

    response.set_cookie(
        key="session_id",
        value=session_id,
        httponly=True,
        secure=True,
        samesite="lax",
        max_age=3600,
        path="/"
    )

    return {
        "message": "Login successful"
    }


@app.get("/profile")
def profile(
    session_id: str | None = Cookie(default=None)
):

    if not session_id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated"
        )

    return {
        "message": "Authenticated",
        "session_id": session_id
    }


@app.post("/logout")
def logout(response: Response):

    response.delete_cookie(
        key="session_id",
        path="/"
    )

    return {
        "message": "Logout successful"
    }
