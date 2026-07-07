from model import ParkingModel
from schema import ParkingInput
from sqlalchemy.orm import Session
from collections.abc import Callable

find_the_parking_in_data: Callable[[Session, ParkingInput], ParkingModel | None] = lambda the_data, new_parking: the_data.query(ParkingModel).filter(ParkingModel.slot_code == new_parking.slot_code).first()

def create_new_parking_space(new_parking: ParkingInput, db: Session):
    check_duplicate = find_the_parking_in_data(db, new_parking)
    if check_duplicate:
        return None 
    new_data =  ParkingModel(
        slot_code = new_parking.slot_code,
        zone_name = new_parking.zone_name,
        max_weight = new_parking.max_weight,
        is_available = new_parking.is_available
    )
    db.add(new_data)
    db.commit()
    db.refresh(new_data)
    return new_data

def get_all_parking(db: Session):
    return db.query(ParkingModel).all()

find_the_parking_by_id:Callable[[Session, int], ParkingModel | None] = lambda the_data, parking_id: the_data.query(ParkingModel).filter(ParkingModel.id == parking_id).first()