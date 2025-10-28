from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"email": "24f1002478@ds.study.iitm.ac.in", "message": "Hello from Codespaces!"}
