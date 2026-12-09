from fastapi import FastAPI

app = FastAPI()


def is_palindrome(value: str) -> bool:
    """Compare the supplied string exactly with its reverse.

    The comparison is case-sensitive and keeps spaces and punctuation
    significant, so the empty string naturally counts as a palindrome.
    """
    return value == value[::-1]


@app.get("/")
def read_root():
    return {"message": "Hello, World!"}
