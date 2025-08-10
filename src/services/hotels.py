from datetime import date

from asyncpg import ForeignKeyViolationError
from sqlalchemy.exc import IntegrityError

from src.exceptions import EmptyTitleException, EmptyLocationException, HotelAlreadyExistsException, \
    ObjectNotFoundException, HotelNotFoundException, EmptyDataException, ForeignKeyException
from src.schemas.hotels import HotelsAdd, HotelsPatch
from src.services.base import BaseService


class HotelService(BaseService):
    async def get_filtered_by_time(
            self,
            pagination,
            title: str | None,
            location: str | None,
            date_from: date,
            date_to: date
    ):
        per_page = pagination.per_page or 5
        return await self.db.hotels.get_filtered_by_time(
            title=title,
            location=location,
            limit=per_page,
            offset=per_page * (pagination.page - 1),
            date_from=date_from,
            date_to=date_to,
        )

    async def get_hotel(self, hotel_id: int):
        return await self.db.hotels.get_one(id=hotel_id)

    async def add_hotel(self, data: HotelsAdd):
        if not data.title:
            raise EmptyTitleException
        if not data.location:
            raise EmptyLocationException
        check_hotel = await self.db.hotels.get_one_or_none_lower(title=data.title)
        if check_hotel:
            raise HotelAlreadyExistsException
        hotel = await self.db.hotels.add(data)
        await self.db.commit()
        return hotel

    async def delete_hotel(self, hotel_id: int):
        try:
            await self.db.hotels.get_one(id=hotel_id)
        except ObjectNotFoundException:
            raise HotelNotFoundException
        try:
            await self.db.hotels.delete(id=hotel_id)
        except IntegrityError as ex:
            if isinstance(ex.orig.__cause__, ForeignKeyViolationError):
                raise ForeignKeyException from ex
            else:
                raise ex
        await self.db.commit()

    async def change_hotel(self, hotel_id: int, hotel_data: HotelsAdd):
        try:
            await self.db.hotels.get_one(id=hotel_id)
        except ObjectNotFoundException:
            raise HotelNotFoundException
        check_hotel = await self.db.hotels.get_one_or_none_lower(title=hotel_data.title)
        if check_hotel:
            raise HotelAlreadyExistsException
        if not hotel_data.title:
            raise EmptyTitleException
        elif not hotel_data.location:
            raise EmptyLocationException
        await self.db.hotels.edit(id=hotel_id, data=hotel_data)
        await self.db.commit()

    async def change_hotel_partially(self, hotel_id: int, hotel_data: HotelsPatch):
        try:
            await self.db.hotels.get_one(id=hotel_id)
        except ObjectNotFoundException:
            raise HotelNotFoundException
        check_hotel = await self.db.hotels.get_one_or_none_lower(title=hotel_data.title)
        if check_hotel:
            raise HotelAlreadyExistsException

        if hasattr(hotel_data, 'title') and hotel_data.title == "":
            raise EmptyTitleException
        if hasattr(hotel_data, 'location') and hotel_data.location == "":
            raise EmptyLocationException
        if not hotel_data.model_dump(exclude_unset=True):
            raise EmptyDataException
        await self.db.hotels.edit(id=hotel_id, data=hotel_data, exclude_unset=True)
        await self.db.commit()
