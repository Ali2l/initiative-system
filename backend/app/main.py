from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.v1 import auth, proposals, reviews, provider_proposals, awards, uploads

app = FastAPI(
    title="National Innovation & Initiative Submission Platform",
    description="MVP API for submitting and managing innovation initiatives",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:3001"],  # Next.js dev server
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth.router, prefix="/api/v1/auth", tags=["Authentication"])
app.include_router(proposals.router, prefix="/api/v1/proposals", tags=["Proposals"])
app.include_router(reviews.router, prefix="/api/v1/reviews", tags=["Reviews"])
app.include_router(provider_proposals.router, prefix="/api/v1/provider-proposals", tags=["Provider Proposals"])
app.include_router(awards.router, prefix="/api/v1/awards", tags=["Awards"])
app.include_router(uploads.router, prefix="/api/v1/uploads", tags=["File Uploads"])


@app.get("/")
def root():
    return {"message": "National Innovation & Initiative Submission Platform API"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}
