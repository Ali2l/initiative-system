from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
from typing import List
import os
import uuid
from pathlib import Path
from app.core.database import get_db
from app.core.dependencies import get_current_user
from app.core.config import settings
from app.models.user import User
from app.models.proposal import Proposal, ProposalAttachment
from app.core.enums import ProposalStatus
from app.schemas.proposal import ProposalAttachment as ProposalAttachmentSchema

router = APIRouter()

# Ensure upload directory exists
UPLOAD_DIR = Path(settings.UPLOAD_DIR)
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

ALLOWED_EXTENSIONS = {".pdf", ".docx", ".doc", ".xlsx", ".xls", ".pptx", ".ppt", ".txt", ".jpg", ".jpeg", ".png"}
MAX_FILE_SIZE = 10 * 1024 * 1024  # 10MB


@router.post("/proposals/{proposal_id}/files", response_model=List[ProposalAttachmentSchema])
async def upload_files(
    proposal_id: int,
    files: List[UploadFile] = File(...),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    proposal = db.query(Proposal).filter(Proposal.id == proposal_id).first()

    if not proposal:
        raise HTTPException(status_code=404, detail="Proposal not found")

    if proposal.submitted_by != current_user.id:
        raise HTTPException(status_code=403, detail="Access denied")

    if proposal.status != ProposalStatus.DRAFT:
        raise HTTPException(status_code=400, detail="Can only upload files to draft proposals")

    uploaded_attachments = []

    for file in files:
        # Check file extension
        file_ext = os.path.splitext(file.filename)[1].lower()
        if file_ext not in ALLOWED_EXTENSIONS:
            raise HTTPException(
                status_code=400,
                detail=f"File type {file_ext} not allowed. Allowed types: {', '.join(ALLOWED_EXTENSIONS)}"
            )

        # Read file content
        content = await file.read()
        file_size = len(content)

        if file_size > MAX_FILE_SIZE:
            raise HTTPException(
                status_code=400,
                detail=f"File {file.filename} exceeds maximum size of 10MB"
            )

        # Generate unique filename
        unique_filename = f"{uuid.uuid4()}{file_ext}"
        file_path = UPLOAD_DIR / unique_filename

        # Save file
        with open(file_path, "wb") as f:
            f.write(content)

        # Create database record
        attachment = ProposalAttachment(
            proposal_id=proposal_id,
            filename=unique_filename,
            original_filename=file.filename,
            file_path=str(file_path),
            file_size=file_size,
            content_type=file.content_type
        )

        db.add(attachment)
        uploaded_attachments.append(attachment)

    db.commit()

    for attachment in uploaded_attachments:
        db.refresh(attachment)

    return uploaded_attachments


@router.get("/files/{file_id}")
async def download_file(
    file_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    attachment = db.query(ProposalAttachment).filter(ProposalAttachment.id == file_id).first()

    if not attachment:
        raise HTTPException(status_code=404, detail="File not found")

    proposal = attachment.proposal

    # Check permissions
    if current_user.role.value == "END_USER" and proposal.submitted_by != current_user.id:
        raise HTTPException(status_code=403, detail="Access denied")

    if not os.path.exists(attachment.file_path):
        raise HTTPException(status_code=404, detail="File not found on server")

    return FileResponse(
        path=attachment.file_path,
        filename=attachment.original_filename,
        media_type=attachment.content_type
    )


@router.delete("/files/{file_id}")
def delete_file(
    file_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    attachment = db.query(ProposalAttachment).filter(ProposalAttachment.id == file_id).first()

    if not attachment:
        raise HTTPException(status_code=404, detail="File not found")

    proposal = attachment.proposal

    if proposal.submitted_by != current_user.id:
        raise HTTPException(status_code=403, detail="Access denied")

    if proposal.status != ProposalStatus.DRAFT:
        raise HTTPException(status_code=400, detail="Can only delete files from draft proposals")

    # Delete file from disk
    if os.path.exists(attachment.file_path):
        os.remove(attachment.file_path)

    # Delete from database
    db.delete(attachment)
    db.commit()

    return {"message": "File deleted successfully"}
