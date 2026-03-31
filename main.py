from fastapi import FastAPI
import imaplib
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware



app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # allow all (for now)
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
# Request body structure
class UserInput(BaseModel):
    email: str
    password: str

# Your function

def fetch_emails(user,password):
    imap_url = 'imap.gmail.com'
    try:
        conn = imaplib.IMAP4_SSL(imap_url)
        conn.login(user, password)
        conn.select('Inbox')

        _, data = conn.search(None, 'ALL')
        mail_id_list = data[0].split()

        if not mail_id_list:
            return False

        last_email_id = mail_id_list[-1]
        _, msg_data = conn.fetch(last_email_id, '(RFC822)')
        conn.logout()

        if msg_data and msg_data[0]:
            return True
        return False

    except Exception as e:
        print(f"Error: {e}")
        return False  

# API route
@app.post("/validate")
def validate_api(user: UserInput):
    result = fetch_emails(user.email, user.password)
    return {"status": result}
@app.get("/health")
def health():
    return {"status": "alive"}
