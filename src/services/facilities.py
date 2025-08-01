from fastapi import HTTPException

from src.exceptions import EmptyTitleException, FacilityAlreadyExistsException
from src.schemas.facilities import Facilities, FacilitiesAdd
from src.services.base import BaseService


class FacilityService(BaseService):
    async def get_facilities(self):
        print("из БД")
        return await self.db.facilities.get_all()

    async def add_facility(self, data: FacilitiesAdd):
        if not data.title:
            raise EmptyTitleException
        check_facility = await self.db.facilities.get_one_or_none_lower(title=data.title)
        if check_facility:
            raise FacilityAlreadyExistsException
        facility: Facilities = await self.db.facilities.add(data)
        await self.db.commit()

        return facility
