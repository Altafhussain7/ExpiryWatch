from fastapi import APIRouter , HTTPException
from app.schemas.documents import (DocumentCreate,DocumentUpdate,DocumentPatch)
router = APIRouter()
documents = []




@router.post("/documents")
def create_document(document: DocumentCreate):
    new_document = document.model_dump()
    new_document["id"] = len(documents) + 1
    documents.append(new_document)
    return {
        "message":"document created successfully",
        "document":new_document
    }



@router.get("/documents")
def get_documents():
   return documents



@router.put("/documents/{document_id}")
def update_document(document_id:int,updated_data:DocumentUpdate):
    for index,document in enumerate(documents):
        if document["id"] == document_id:
            documents[index] = {
                "id" : document_id,
                **updated_data.model_dump()
            }
            return {
                "message": "Document fully updated!",
                "document": documents[index]
            }
    raise HTTPException(status_code=404,detail="Document not found!")


@router.patch("/documents/{document_id}")
def patch_document(document_id: int, updated_data: DocumentPatch):

    for document in documents:
        if document["id"] == document_id:

            changes = updated_data.model_dump(exclude_unset=True)
            document.update(changes)

            return {
                "message": "Document partially updated!",
                "document": document
            }

    raise HTTPException(status_code=404, detail="Document not found")



@router.delete("/documents/{document_id}")
def delete_document(document_id: int):

    for index, document in enumerate(documents):
        if document["id"] == document_id:

            deleted_document = documents.pop(index)

            return {
                "message": "Document deleted successfully!",
                "document": deleted_document
            }

    raise HTTPException(status_code=404, detail="Document not found")



