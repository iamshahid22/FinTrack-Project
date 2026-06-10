from fastapi import APIRouter

router = APIRouter()


@router.get("/health")
def check_health():
    return {
        "status": "success",
        "message": "FinTrack API is running"
    }