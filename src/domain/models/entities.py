from dataclasses import dataclass, field
from datetime import datetime
from typing import List, Optional

@dataclass
class User:
    id: Optional[int]
    username: str
    email: str
    password_hash: str
    role: str = "cliente" # cliente, admin, recep

@dataclass
class Room:
    id: Optional[int]
    hotel_id: int
    type: str
    price: float
    capacity: int
    is_available: bool = True

@dataclass
class Hotel:
    id: Optional[int]
    name: str
    city: str
    description: str
    image_url: str
    rooms: List[Room] = field(default_factory=list)

@dataclass
class Reservation:
    id: Optional[int]
    user_id: int
    room_id: int
    check_in: datetime
    check_out: datetime
    total_price: float
    status: str = "confirmada" # confirmada, cancelada
