from typing import List, Optional
from src.domain.models.entities import Hotel, Room, User, Reservation
from src.infrastructure.persistence.models import db, HotelModel, RoomModel, UserModel, ReservationModel

class HotelRepository:
    @staticmethod
    def get_all() -> List[Hotel]:
        models = HotelModel.query.all()
        return [Hotel(
            id=m.id, name=m.name, city=m.city, 
            description=m.description, image_url=m.image_url
        ) for m in models]

    @staticmethod
    def get_by_id(hotel_id: int) -> Optional[Hotel]:
        m = HotelModel.query.get(hotel_id)
        if not m: return None
        rooms = [Room(
            id=r.id, hotel_id=r.hotel_id, type=r.type, 
            price=r.price, capacity=r.capacity, is_available=r.is_available
        ) for r in m.rooms]
        return Hotel(
            id=m.id, name=m.name, city=m.city, 
            description=m.description, image_url=m.image_url,
            rooms=rooms
        )

    @staticmethod
    def search_by_city(city: str) -> List[Hotel]:
        models = HotelModel.query.filter(HotelModel.city.ilike(f'%{city}%')).all()
        return [Hotel(
            id=m.id, name=m.name, city=m.city, 
            description=m.description, image_url=m.image_url
        ) for m in models]

    @staticmethod
    def search(query: str) -> List[Hotel]:
        models = HotelModel.query.filter(
            (HotelModel.name.ilike(f'%{query}%')) | 
            (HotelModel.city.ilike(f'%{query}%'))
        ).all()
        return [Hotel(
            id=m.id, name=m.name, city=m.city, 
            description=m.description, image_url=m.image_url
        ) for m in models]
