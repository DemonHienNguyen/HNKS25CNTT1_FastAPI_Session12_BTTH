from pydantic import BaseModel, ConfigDict, Field
from typing import Generic, TypeVar, Any

class DocumentAdd(BaseModel):
    title: str = Field(...,min_length=1, examples=["Python"], description="Tên tài liệu")
    subject: str = Field(..., min_length=1, examples=["Lập Trình Python "], description= "Nhập tên môn học")
    document_type: str = Field(...,min_length=1, examples=["Lập trình", "Code"], description="Nhập loại tài liệu")
    file_url: str = Field(..., examples=["https://portal.rikkei.edu.vn/learn/217/homework/9487"], description="Nhập Đường dẫn tài liệu")
    
class DocumentOutput(BaseModel):
    title: str 
    subject: str 
    document_type: str 
    file_url: str 
    
    model_config = ConfigDict(
        from_attributes=True 
    )

T = TypeVar("T")

class RespondModelAPI(BaseModel, Generic[T]):
    status_code: int 
    message: str
    data: T | None = Field(default=None)
    error: str | list[dict[str, Any]] | None = Field(default=None)
    timestamp: str 
    path: str  

