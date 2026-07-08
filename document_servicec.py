from model import DocumentModel
from sqlalchemy.orm import Session
from schema import DocumentAdd

def get_all(db: Session):
    return db.query(DocumentModel).all()

def insert_new_document(db: Session, new_doc: DocumentAdd):
    new_data = DocumentModel(
        title= new_doc.title,
        subject = new_doc.subject,
        document_type = new_doc.document_type,
        file_url = new_doc.file_url
    )
    db.add(new_data)
    db.commit()
    db.refresh(new_data)
    return new_data

def delete_doc(db: Session, doc_id: int):
    the_delete_doc = db.query(DocumentModel).filter(DocumentModel.id == doc_id).first()
    if the_delete_doc:
        db.delete(the_delete_doc)
        db.commit()
        return True 
    return False 