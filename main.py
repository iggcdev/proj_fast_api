
from fastapi import FastAPI, HTTPException, status, Response, Path
from models import Curso

app = FastAPI()

cursos = {
    1:{
        "title":"Program for leigos",
        "aulas":112,
        "hours":58
    },
    2:{
        "title":"algoritms e logica",
        "aulas":87,
        "hours":67
    }
}
@app.get('/cursos')
async def get_cursos():
    return cursos

@app.get('/cursos/{curso_id}')
async def get_curso(curso_id: int):
    try:
        curso = cursos[curso_id]
        return curso
    except KeyError:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail='Curso não encontrado.')

@app.post('/cursos', status_code=status.HTTP_201_CREATED)
async def post_curso(curso: Curso):
    next_id: int = len(cursos) + 1
    cursos[next_id] = curso
    del curso.id
    return curso

@app.put('/cursos/{curso_id}',status_code=status.HTTP_201_CREATED)
async def put_curso(curso_id: int, curso: Curso):
    if curso_id in cursos:
        cursos[curso_id] =  curso
        curso.id = curso_id
        del curso.id
        return curso
    else:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"Não existe um curso com o id: {curso_id}")

@app.delete('/cursos/{curso_id}')
async def delete_curso(curso_id:int):
    if curso_id in cursos:
        del cursos[curso_id]
        return Response(status_code=status.HTTP_204_NO_CONTENT)
    else:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"Não existe um curso com o id: {curso_id}.")

if __name__ == '__main__':
    print('main.py')
    import uvicorn

    uvicorn.run("main:app",
                host="0.0.0.0",
                port=8000,
                log_level="info",
                debug=True,
                reload=True)
