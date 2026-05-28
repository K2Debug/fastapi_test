import string
import random
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins = ["*"],
    allow_methods = ["*"],
    allow_headers = ["*"],
)

def generate_password(length=12, use_digits=True, use_specials=True):
    # Base character set: letters
    chars = string.ascii_letters
    
    # Add digits if requested
    if use_digits:
        chars += string.digits
    
    # Add punctuation if requested
    if use_specials:
        chars += string.punctuation
    
    # Ensure we have enough variety
    if not chars:
        raise ValueError("Character set cannot be empty.")
    
    # Generate password
    password = ''.join(random.choice(chars) for _ in range(length))
    return password

@app.get("/api/generate")
def get_password(length: int=12, use_digits: bool=True, use_specials: bool=True):
    new_password = generate_password(length, use_digits, use_specials)
    return {"password": new_password}
