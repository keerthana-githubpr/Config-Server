import random
 
from fastapi import FastAPI, HTTPException
 
app = FastAPI(title="Todo API")
 
todos = [
    {
        "userId": 1,
        "id": i,
        "title": "delectus aut autem",
        "completed": random.choice([True, False]),
    }
    for i in range(1, 11)
]
 
 
@app.get("/")
def root():
    return {"message": "Todo API is running. Try GET /todos/1"}
 
 
@app.get("/todos/{todo_id}")
def get_todo(todo_id: int):
    for item in todos:
        if item["id"] == todo_id:
            return item
    raise HTTPException(status_code=404, detail="Todo not found")
 
 
if __name__ == "__main__":
    import os
    import uvicorn
 
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)
 
