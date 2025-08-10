from datetime import date

from asyncpg import ForeignKeyViolationError
from sqlalchemy.exc import IntegrityError

from src.exceptions import RoomNotFoundException, ObjectNotFoundException, HotelNotFoundException, \
    InvalidDatesRangeException, HotelNotFoundHTTPException, ForeignKeyException, \
    ZeroOrNegativePriceException, ZeroOrNegativeQtyException, EmptyTitleException
from src.schemas.facilities import RoomsFacilitiesAdd
from src.schemas.hotels import Hotels
from src.schemas.rooms import RoomsAddRequest, RoomsAdd, RoomsPatchRequest, Rooms
from src.services.base import BaseService


class RoomService(BaseService):
    async def get_rooms(
            self,
            hotel_id: int,
            date_from: date,
            date_to: date
    ):
        try:
            rooms_data = await self.db.rooms.get_filtered_by_time(
                hotel_id=hotel_id,
                date_from=date_from,
                date_to=date_to
            )
        except InvalidDatesRangeException as ex:
            raise InvalidDatesRangeException from ex
        return rooms_data

    async def get_room(self, hotel_id: int, room_id: int):
        try:
            room_data: Rooms = await self.db.rooms.get_one(id=room_id, hotel_id=hotel_id)
        except ObjectNotFoundException:
            raise RoomNotFoundException
        return room_data

    async def add_room(
            self,
            hotel_id: int,
            room_data: RoomsAddRequest
    ):
        if not room_data.title:
            raise EmptyTitleException
        try:
            await self.db.hotels.get_one(id=hotel_id)
        except ObjectNotFoundException as ex:
            raise HotelNotFoundHTTPException from ex
        _room_data = RoomsAdd(hotel_id=hotel_id, **room_data.model_dump())
        if _room_data.price <= 0:
            raise ZeroOrNegativePriceException
        elif _room_data.quantity <= 0:
            raise ZeroOrNegativeQtyException
        room = await self.db.rooms.add(_room_data)
        rooms_facilities_data = [
            RoomsFacilitiesAdd(room_id=room.id, facility_id=f_id) for f_id in room_data.facilities_ids
        ]
        if rooms_facilities_data:
            try:
                await self.db.rooms_facilities.add_bulk(rooms_facilities_data)
            except IntegrityError as ex:
                if isinstance(ex.orig.__cause__, ForeignKeyViolationError):
                    raise ForeignKeyException from ex
                else:
                    raise ex
        await self.db.commit()
        return room

    async def delete_room(self, hotel_id: int, room_id: int):
        try:
            room: Rooms = await self.db.rooms.get_one(id=room_id)
        except ObjectNotFoundException:
            raise RoomNotFoundException
        try:
            await self.db.hotels.get_one(id=hotel_id)
        except ObjectNotFoundException:
            raise HotelNotFoundException
        try:
            await self.db.rooms.delete(id=room_id, hotel_id=hotel_id)
            await self.db.commit()
        except IntegrityError as ex:
            if isinstance(ex.orig.__cause__, ForeignKeyViolationError):
                raise ForeignKeyException from ex
            else:
                raise ex
        return room

    async def change_room(self, hotel_id: int, room_id: int, room_data: RoomsAddRequest):
        try:
            room: Rooms = await self.db.rooms.get_one(id=room_id)
        except ObjectNotFoundException:
            raise RoomNotFoundException
        try:
            await self.db.hotels.get_one(id=hotel_id)
        except ObjectNotFoundException:
            raise HotelNotFoundException
        if not room_data.title:
            raise EmptyTitleException
        _room_data = RoomsAdd(hotel_id=hotel_id, **room_data.model_dump())
        if _room_data.price <= 0:
            raise ZeroOrNegativePriceException
        elif _room_data.quantity <= 0:
            raise ZeroOrNegativeQtyException
        await self.db.rooms.edit(id=room_id, data=_room_data)
        await self.db.rooms_facilities.delete(room_id=room_id)
        rooms_facilities_data = [
            RoomsFacilitiesAdd(room_id=room_id, facility_id=f_id) for f_id in room_data.facilities_ids
        ]
        try:
            await self.db.rooms_facilities.add_bulk(rooms_facilities_data)
        except IntegrityError as ex:
            if isinstance(ex.orig.__cause__, ForeignKeyViolationError):
                raise ForeignKeyException from ex
            else:
                raise ex
        await self.db.commit()

    async def change_room_partially(
            self, hotel_id: int, room_id: int, room_data: RoomsPatchRequest
    ):
        try:
            room: Rooms = await self.db.rooms.get_one(id=room_id)
        except ObjectNotFoundException:
            raise RoomNotFoundException
        try:
            await self.db.hotels.get_one(id=hotel_id)
        except ObjectNotFoundException:
            raise HotelNotFoundException
        if not room_data.title:
            raise EmptyTitleException
        _room_data = RoomsAdd(hotel_id=hotel_id, **room_data.model_dump())
        if _room_data.price <= 0:
            raise ZeroOrNegativePriceException
        elif _room_data.quantity <= 0:
            raise ZeroOrNegativeQtyException
        await self.db.rooms.edit(id=room_id, data=_room_data)

        current_facilities = await self.db.rooms_facilities.get_all(room_id=room_id)
        current_facility_ids = {facility.facility_id for facility in current_facilities}

        new_facility_ids = set(room_data.facilities_ids)
        facilities_to_add = new_facility_ids - current_facility_ids
        facilities_to_remove = current_facility_ids - new_facility_ids

        if facilities_to_remove:
            for facility_id in facilities_to_remove:
                await self.db.rooms_facilities.delete(room_id=room_id, facility_id=facility_id)

        if facilities_to_add:
            rooms_facilities_data = [
                RoomsFacilitiesAdd(room_id=room_id, facility_id=f_id) for f_id in facilities_to_add
            ]
            try:
                await self.db.rooms_facilities.add_bulk(rooms_facilities_data)
            except IntegrityError as ex:
                if isinstance(ex.orig.__cause__, ForeignKeyViolationError):
                    raise ForeignKeyException from ex
                else:
                    raise ex

        await self.db.commit()
