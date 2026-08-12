from fastapi import FastAPI 

app = FastAPI()

@app.get("/")
async def root():
    return {"message": "Hello welcome IM your Ai Assistant ",
            "status": "success"
            }
