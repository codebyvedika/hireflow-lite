from fastapi import APIRouter

from app.api.routes import applications, candidates, jobs

api_router = APIRouter()
api_router.include_router(jobs.router)
api_router.include_router(candidates.router)
api_router.include_router(applications.router)