from fastapi import APIRouter

router = APIRouter()

@router.post("/")
def post_user():
    return {"message" : "user added"}
