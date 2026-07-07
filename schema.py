from pydantic import BaseModel, Field
from typing import Generic, TypeVar, Any

class ParkingInput(BaseModel):
    slot_code: str = Field(..., min_length=1, examples=["P-B-02"], description="Điền Mã vị trí đỗ")
    zone_name: str = Field(..., min_length=3, examples=["Khu vực xe 7 chỗ"], description="Tên khu vực")
    max_weight: int = Field(..., gt=0, examples=[10, 20], description="Tải trọng tối đa")
    is_available: bool = Field(..., examples=[True, False], description="Trạng thái")

class ParkingOutput(BaseModel):
    id: int 
    slot_code: str
    zone_name: str 
    max_weight: int 
    is_available: bool


T = TypeVar("T")
class RespondModelAPI(BaseModel, Generic[T]):
    status_code: int
    message: str
    error: str | list[dict[str, Any]] | None = Field(default=None)
    data: T
    path: str
    timestamp: str
    
