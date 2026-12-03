from fastapi import APIRouter , HTTPException,status
from sqlalchemy.orm import Session
from fastapi import Depends
from app.services.expiry import calculate_expiry_status           


from app.schemas.documents import (DocumentCreate,DocumentUpdate,DocumentPatch,DocumentResponse)
from app.database import get_db
from app.models.document import Document
router = APIRouter()




@router.post("/documents", status_code=status.HTTP_201_CREATED)
def create_document(
    document: DocumentCreate,
    db: Session = Depends(get_db)
):
    new_document = Document(**document.model_dump())

    db.add(new_document)
    db.commit()
    db.refresh(new_document)

    return {
        "message": "Document created successfully!",
        "document": new_document
    }

@router.get(
    "/documents",
    status_code=status.HTTP_200_OK,
    response_model=list[DocumentResponse]
)

@router.get(
    "/documents",
    status_code=status.HTTP_200_OK,
    response_model=list[DocumentResponse]
)
def get_documents(
    status_filter: str | None = None,
    db: Session = Depends(get_db)
):
    documents = db.query(Document).all()

    result = []

    for document in documents:

        expiry_info = calculate_expiry_status(
            document.expiry_date
        )

        result.append({
            "id": document.id,
            "name": document.name,
            "category": document.category,
            "expiry_date": document.expiry_date,
            "days_remaining": expiry_info["days_remaining"],
            "status": expiry_info["status"]
        })
    if status_filter is not None:
        result = [
            document for document in result
            if document["status"].lower() == status_filter.lower()
        ]

    return result



@router.put("/documents/{document_id}")
def update_document(
    document_id: int,
    updated_data: DocumentUpdate,
    db: Session = Depends(get_db)
):
    document = db.query(Document).filter(
        Document.id == document_id
    ).first()

    if document is None:
        raise HTTPException(
            status_code=404,
            detail="Document not found!"
        )

    document.name = updated_data.name
    document.category = updated_data.category
    document.expiry_date = updated_data.expiry_date

    db.commit()
    db.refresh(document)

    return {
        "message": "Document fully updated!",
        "document": document
    }

@router.patch("/documents/{document_id}")
def patch_document(
    document_id: int,
    updated_data: DocumentPatch,
    db: Session = Depends(get_db)
):
    document = db.query(Document).filter(
        Document.id == document_id
    ).first()

    if document is None:
        raise HTTPException(
            status_code=404,
            detail="Document not found!"
        )

    changes = updated_data.model_dump(exclude_unset=True)

    for key, value in changes.items():
        setattr(document, key, value)

    db.commit()
    db.refresh(document)

    return {
        "message": "Document partially updated!",
        "document": document
    }

@router.delete("/documents/{document_id}")
def delete_document(
    document_id: int,
    db: Session = Depends(get_db)
):
    document = db.query(Document).filter(
        Document.id == document_id
    ).first()

    if document is None:
        raise HTTPException(
            status_code=404,
            detail="Document not found!"
        )

    db.delete(document)
    db.commit()

    return {
        "message": "Document deleted successfully!",
        "document": document
    }


