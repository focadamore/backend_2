from datetime import date

from fastapi import Body, APIRouter, Query

from src.api.dependencies import DBDep
from src.exceptions import (
    InvalidDatesRangeException,
    RoomNotFoundHTTPException,
    HotelNotFoundException,
    HotelNotFoundHTTPException,
    InvalidDatesRangeHTTPException,
    RoomNotFoundException,
    ForeignKeyException,
    ForeignKeyBookingsHTTPException,
    ForeignKeyFacilityHTTPException,
    ZeroOrNegativeQtyException,
    ZeroOrNegativeQtyHTTPException,
    ZeroOrNegativePriceException,
    ZeroOrNegativePriceHTTPException,
    EmptyTitleException,
    EmptyTitleRoomHTTPException,
)
from src.schemas.rooms import RoomsAddRequest, RoomsPatchRequest, Rooms
from src.services.rooms import RoomService

router = APIRouter(prefix="/hotels", tags=["Номера отелей"])


@router.get("/{hotel_id}/rooms", summary="Просмотр всех номеров отеля")
async def get_rooms(
    db: DBDep,
    hotel_id: int,
    date_from: date = Query(example="2025-06-29"),
    date_to: date = Query(example="2025-07-10"),
):
    try:
        rooms_data = await RoomService(db).get_rooms(
            hotel_id=hotel_id, date_from=date_from, date_to=date_to
        )
    except InvalidDatesRangeException:
        raise InvalidDatesRangeHTTPException
    return rooms_data


@router.get("/{hotel_id}/rooms/{room_id}", summary="Поиск номера по id")
async def get_room(db: DBDep, hotel_id: int, room_id: int):
    try:
        room_data = await RoomService(db).get_room(room_id=room_id, hotel_id=hotel_id)
    except RoomNotFoundException:
        raise RoomNotFoundHTTPException
    return room_data


@router.post("/{hotel_id}/rooms", summary="Добавление нового номера")
async def add_room(
    db: DBDep,
    hotel_id: int,
    room_data: RoomsAddRequest = Body(
        openapi_examples={
            "1": {
                "summary": "С описанием",
                "value": {
                    "title": "Двухместный люкс",
                    "description": "2-места, кондиционер, балкон",
                    "price": "10000",
                    "quantity": "4",
                    "facilities_ids": [],
                },
            },
            "2": {
                "summary": "Без описания",
                "value": {
                    "title": "Одноместный обычный",
                    "description": "",
                    "price": "5000",
                    "quantity": "8",
                    "facilities_ids": [3, 4],
                },
            },
        }
    ),
):
    try:
        room: Rooms = await RoomService(db).add_room(hotel_id, room_data)
    except HotelNotFoundException:
        raise HotelNotFoundHTTPException
    except ForeignKeyException:
        raise ForeignKeyFacilityHTTPException
    except ZeroOrNegativeQtyException:
        raise ZeroOrNegativeQtyHTTPException
    except ZeroOrNegativePriceException:
        raise ZeroOrNegativePriceHTTPException
    except EmptyTitleException:
        raise EmptyTitleRoomHTTPException

    return {"status": "OK", "data": room}


@router.delete("/{hotel_id}/rooms/{room_id}", summary="Удаление номера")
async def delete_room(db: DBDep, hotel_id: int, room_id: int):
    try:
        room = await RoomService(db).delete_room(room_id=room_id, hotel_id=hotel_id)
    except RoomNotFoundException:
        raise RoomNotFoundHTTPException
    except HotelNotFoundException:
        raise HotelNotFoundHTTPException
    except ForeignKeyException:
        raise ForeignKeyBookingsHTTPException
    return {"status": "OK", "deleted_data": room}


@router.put("/{hotel_id}/rooms/{room_id}", summary="Изменение всех данных номера")
async def change_room(db: DBDep, hotel_id: int, room_id: int, room_data: RoomsAddRequest):
    try:
        await RoomService(db).change_room(hotel_id=hotel_id, room_id=room_id, room_data=room_data)
    except RoomNotFoundException:
        raise RoomNotFoundHTTPException
    except HotelNotFoundException:
        raise HotelNotFoundHTTPException
    except ZeroOrNegativeQtyException:
        raise ZeroOrNegativeQtyHTTPException
    except ZeroOrNegativePriceException:
        raise ZeroOrNegativePriceHTTPException
    except EmptyTitleException:
        raise EmptyTitleRoomHTTPException
    except ForeignKeyException:
        raise ForeignKeyFacilityHTTPException
    return {"status": 200}


@router.patch("/{hotel_id}/rooms/{room_id}", summary="Изменение одного или нескольких тэгов номера")
async def change_room_partially(
    db: DBDep, hotel_id: int, room_id: int, room_data: RoomsPatchRequest
):
    try:
        await RoomService(db).change_room_partially(
            hotel_id=hotel_id, room_id=room_id, room_data=room_data
        )
    except RoomNotFoundException:
        raise RoomNotFoundHTTPException
    except HotelNotFoundException:
        raise HotelNotFoundHTTPException
    except ZeroOrNegativeQtyException:
        raise ZeroOrNegativeQtyHTTPException
    except ZeroOrNegativePriceException:
        raise ZeroOrNegativePriceHTTPException
    except EmptyTitleException:
        raise EmptyTitleRoomHTTPException
    except ForeignKeyException:
        raise ForeignKeyFacilityHTTPException
    return {"status": 200}
