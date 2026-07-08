from fastapi import FastAPI, status, HTTPException
from fastapi.requests import Request 
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from database import Base, engine, data_base 
from model import DocumentModel 
from schema import DocumentAdd, RespondModelAPI, DocumentOutput
from typing import cast, Any
from datetime import datetime, timezone
from document_servicec import get_all, insert_new_document, delete_doc

get_the_system_time = lambda: datetime.now(timezone.utc).isoformat()

Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.exception_handler(HTTPException)
def http_handler_error(request: Request, exc: HTTPException):
    if isinstance(exc.detail, dict):
        detail = cast(dict[str, Any], exc.detail)
        message = detail["message"]
        error = detail["error"]
    else: 
        message = exc.detail
        error = None
    return JSONResponse(
        status_code=exc.status_code,
        content=RespondModelAPI[None](
            status_code=exc.status_code,
            message=message,
            data= None,
            error= error,
            timestamp=get_the_system_time(),
            path=request.url.path
        ).model_dump(mode="json")
    )

@app.exception_handler(RequestValidationError)
def validate_exception_error(request: Request, exc: RequestValidationError):
    error = cast(list[dict[str, Any]], exc.errors())
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
        content=RespondModelAPI[None](
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            message="UNPROCESSABLE_CONTENT",
            data= None,
            error= error,
            timestamp=get_the_system_time(),
            path=request.url.path
        ).model_dump(mode="json")
    )
@app.exception_handler(Exception)
def global_exception_error(request: Request, exc: Exception):
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content=RespondModelAPI[None](
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            message="Lỗi về máy chủ, vui lòng chờ đợi :D",
            data= None,
            error= "INTERNAL_SERVER_ERROR",
            timestamp=get_the_system_time(),
            path=request.url.path
        ).model_dump(mode="json")
    )
    
@app.get("/documents", response_model=RespondModelAPI[list[DocumentOutput]], status_code=status.HTTP_200_OK)
def get_all_document(requset: Request, db:data_base):
    return RespondModelAPI(
        status_code= status.HTTP_200_OK,
        message= "Danh sách các môn học",
        data= get_all(db),
        error= None,
        timestamp= get_the_system_time(),
        path= requset.url.path
    )
    
@app.post("/documents", response_model=RespondModelAPI[DocumentOutput], status_code=status.HTTP_201_CREATED)
def create_new_document(request: Request, db:data_base, new_doc: DocumentAdd):
    new_data = insert_new_document(db, new_doc)
    return RespondModelAPI(
        status_code= status.HTTP_201_CREATED,
        message= "Thêm môn học thành công !",
        data= new_data,
        error= None,
        timestamp= get_the_system_time(),
        path= request.url.path
    )
@app.delete("/documents/{document_id}", response_model=RespondModelAPI[None], status_code=status.HTTP_202_ACCEPTED)
def delete_document(request: Request,document_id:int, db:data_base):
    check_delete = delete_doc(db, document_id)
    if not check_delete:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={
                "message": f"Lỗi không tìm thấy mã {document_id}",
                "error": "ERROR NOT FOUND"
            }
        )
    return RespondModelAPI[None](
        status_code= status.HTTP_202_ACCEPTED,
        message="xóa thành công",
        data=None,
        error=None,
        timestamp=get_the_system_time(),
        path=request.url.path,
    )