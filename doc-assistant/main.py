from fastapi import FastAPI

# Create the FastAPI instance
app = FastAPI()


# Define a route using the instance
@app.get("/")
async def root():
    return {"message": "Hello World"}
