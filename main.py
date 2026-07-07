from fastapi import FastAPI, Depends, status, HTTPException
from fastapi.requests import Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from database import get_db, engine, Base
from model import ParkingModel
from schema import ParkingInput, RespondModelAPI, ParkingOutput
from typing import Annotated, cast, Any
from sqlalchemy.orm import Session
from datetime import datetime, timezone
from user_service import create_new_parking_space, get_all_parking, find_the_parking_by_id

app = FastAPI(
    title="Bài tập thực hành 01"
)

Base.metadata.create_all(bind=engine)
data_base = Annotated[Session, Depends(get_db)]
@app.exception_handler(HTTPException)
async def http_handler_error(request: Request, exc: HTTPException):
    if isinstance(exc.detail, dict):
        detail = cast(dict[str, Any], exc.detail)
        message = detail["message"]
        error = detail ["error"]
    else:
        message = exc.detail
        error = "ERROR"
    return JSONResponse(
        status_code=exc.status_code,
        content=RespondModelAPI[None](
            status_code=exc.status_code,
            message=message,
            data=None,
            error=error,
            path=request.url.path,
            timestamp=datetime.now(timezone.utc).isoformat()
        ).model_dump(mode="json")
    )
@app.exception_handler(RequestValidationError)
async def validation_handler_error(request: Request, exc: RequestValidationError):
    error = cast(list[dict[str, Any]], exc.errors())
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
        content=RespondModelAPI[None](
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            message="UNPROCESSABLE CONTENT",
            data= None,
            error= error,
            path=request.url.path,
            timestamp=datetime.now(timezone.utc).isoformat()
        ).model_dump(mode="json")
    )

@app.get("/parking-slots", response_model=RespondModelAPI[list[ParkingOutput]], status_code=status.HTTP_200_OK)
async def get_all_parking_slot(request: Request, db: data_base):
    data = get_all_parking(db)
    return RespondModelAPI(
        status_code=status.HTTP_200_OK,
        message="Lấy danh sách các bãi đỗ xe thành công !",
        data=data,
        error=None,
        timestamp=datetime.now(timezone.utc).isoformat(),
        path=request.url.path
    )
@app.get("/parking-slots/{slot_id}", response_model=RespondModelAPI[ParkingOutput], status_code=status.HTTP_200_OK)
async def get_detail_parking(request: Request,slot_id: int, db: data_base):
    the_detail = find_the_parking_by_id(db, slot_id)
    if the_detail is None:
        raise HTTPException(
            status_code= status.HTTP_404_NOT_FOUND,
            detail={
                "message": "Parking slot not found",
                "error": "Not Found"
            }
        )
    return RespondModelAPI(
        status_code=status.HTTP_200_OK,
        message="Chi tiết vị trí bãi đỗ xe",
        error= None,
        data= the_detail,
        timestamp= datetime.now(timezone.utc).isoformat(),
        path= request.url.path
    )


@app.post("/parking-slots", response_model=RespondModelAPI[ParkingOutput], status_code=status.HTTP_201_CREATED)
async def add_new_parking(request: Request, new_parking: ParkingInput, db: data_base):
    new_parking  = create_new_parking_space(new_parking, db)
    if new_parking is None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail={
                "message": "Lỗi Mã Slot_code đã tồn tại  !",
                "error": "SLOT CODE ARE DUPLICATE !"
            }
        )
    return RespondModelAPI(
        status_code=status.HTTP_201_CREATED,
        message="Thêm vị trí đỗ xe thành công",
        error=None,
        data= new_parking,
        path= request.url.path,
        timestamp= datetime.now(timezone.utc).isoformat()
    )