from fastapi import FastAPI
from app.routes.upload import router as upload_router
from app.routes.analyze import router as analyze_router

app = FastAPI(title="Veefyed Image Analyzer")
app.include_router(upload_router)
app.include_router(analyze_router)
