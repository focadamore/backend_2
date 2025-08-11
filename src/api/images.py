from fastapi import APIRouter, UploadFile

from src.exceptions import (
    IncorrectExtensionHTTPException,
    IncorrectExtensionException,
    SizeTooLargeException,
    SizeTooLargeHTTPException,
)
from src.services.images import ImageService

router = APIRouter(prefix="/images", tags=["Изображения"])


@router.post("", summary="Сохранение изображения")
def upload_image(file: UploadFile):
    try:
        ImageService().upload_image(file)
    except IncorrectExtensionException:
        raise IncorrectExtensionHTTPException
    except SizeTooLargeException:
        raise SizeTooLargeHTTPException
