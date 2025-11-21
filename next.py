from fastapi import FastAPI
from fastapi import Body

app = FastAPI()

@app.get('/')
async def root():
    return {'message': 'Hello, World'}

@app.post('/posts')
async def create_post(payload: dict = Body(...)):
    # print(payload)
    try:
        if payload['title'] == "Tashkent City":
            return {"message": f'title: {payload["title"]}, \
                    content: {payload['content']}'}
        else:
            return {'error': 'Not expected post!'}

    except Exception as e:
        pass