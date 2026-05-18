from datetime import datetime
from src.infrastructure.persistence.models import db, ReservationModel
from src.infrastructure.persistence.repository import HotelRepository

class BookingService:
    @staticmethod
    def create_reservation(user_id: int, room_id: int, check_in: datetime, check_out: datetime, total_price: float) -> ReservationModel:
        # Aquí irían las validaciones de dominio complejas si existieran
        new_res = ReservationModel(
            user_id=user_id, 
            room_id=room_id, 
            check_in=check_in, 
            check_out=check_out, 
            total_price=total_price
        )
        db.session.add(new_res)
        db.session.commit()
        return new_res

    @staticmethod
    def cancel_reservation(res_id: int, user_id: int, user_role: str) -> bool:
        res = ReservationModel.query.get(res_id)
        if not res: return False
        
        if res.user_id == user_id or user_role in ['admin', 'recep']:
            res.status = 'cancelada'
            db.session.commit()
            return True
        return False
