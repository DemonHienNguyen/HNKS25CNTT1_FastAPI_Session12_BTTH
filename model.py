from database import Base 
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import Integer, String, Text

class DocumentModel(Base):
    __tablename__ = "documents"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    title: Mapped[str] = mapped_column(String(50), nullable=False)
    subject: Mapped[str] = mapped_column(String(200), nullable=False)
    document_type: Mapped[str] = mapped_column(String(150))
    file_url: Mapped[str] = mapped_column(Text)