from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# In-memory data (temporary database)
stories = [
    {"id": 1, "title": "First Salary", "amount": 15000},
    {"id": 2, "title": "College Savings", "amount": 8000}
]

# Model for POST request
class Story(BaseModel):
    title: str
    amount: int


@app.get("/")
def root():
    return {"message": "Hello Harshi, backend is working!"}


@app.get("/stories")
def get_stories():
    return {"stories": stories}


@app.post("/stories")
def add_story(story: Story):
    new_id = len(stories) + 1
    new_story = {
        "id": new_id,
        "title": story.title,
        "amount": story.amount
    }
    stories.append(new_story)
    return {
        "message": "Story added successfully",
        "story": new_story
    }

