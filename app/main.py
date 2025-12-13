from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routers import posts, categories, tags, users, comments, servicos, projetos, clientes, upload, auth

app = FastAPI(
    title="Blog API",
    description="API completa para gerenciamento de blog",
    version="1.0.0"
)

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth.router)
app.include_router(posts.router)
app.include_router(categories.router)
app.include_router(tags.router)
app.include_router(users.router)
app.include_router(comments.router)
app.include_router(servicos.router)
app.include_router(projetos.router)
app.include_router(clientes.router)
app.include_router(upload.router)


@app.get("/")
def root():
    return {
        "message": "Blog API",
        "version": "1.0.0",
        "docs": "/docs"
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}
