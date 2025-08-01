import shutil

from fastapi import UploadFile

from src.exceptions import IncorrectExtensionException, SizeTooLargeException
from src.tasks.tasks import resize_image
from src.services.base import BaseService


class ImageService(BaseService):
    ALLOWED_IMAGE_TYPES = {'jpg', 'jpeg', 'png', 'gif', 'bmp'}
    MAX_FILE_SIZE = 10 * 1024 * 1024

    def _get_file_extension(self, filename: str) -> str:
        return filename.split('.')[-1].lower() if '.' in filename else ''

    def upload_image(self, file: UploadFile):
        if file.size > self.MAX_FILE_SIZE:
            raise SizeTooLargeException

        filename = file.filename
        file_extension = self._get_file_extension(filename)
        if file_extension.lower() not in self.ALLOWED_IMAGE_TYPES:
            raise IncorrectExtensionException

        image_path = f"src/static/images/{file.filename}"
        with open(image_path, "wb+") as new_file:
            shutil.copyfileobj(file.file, new_file)

        resize_image.delay(image_path)
