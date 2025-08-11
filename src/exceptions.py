from fastapi import HTTPException


class NabronirovalException(Exception):
    detail = "Some Error Occurred. See log trace for details"

    def __init__(self, *args, **kwargs):
        super().__init__(self.detail, *args, **kwargs)


class ObjectNotFoundException(NabronirovalException):
    detail = "Объект не найден"


class MandatoryFieldsException(NabronirovalException):
    detail = "Не заполнены обязательные поля"


class UserNotFoundException(NabronirovalException):
    detail = "Пользователь не найден"


class RoomNotFoundException(NabronirovalException):
    detail = "Номер не найден"


class HotelNotFoundException(NabronirovalException):
    detail = "Номер не найден"


class IncorrectPasswordException(NabronirovalException):
    detail = "Некорректный пароль"


class IncorrectExtensionException(NabronirovalException):
    detail = "Некорректное расширение файла"


class SizeTooLargeException(NabronirovalException):
    detail = "Слишком большой размер файла"


class NoFreeRoomsLeftException(NabronirovalException):
    detail = "Не осталось свободных номеров"


class ObjectAlreadyExistsException(NabronirovalException):
    detail = "Ошибка целостности данных (PK). Объект уже существует"


class UserAlreadyExistsException(NabronirovalException):
    detail = "Пользователь уже существует"


class HotelAlreadyExistsException(NabronirovalException):
    detail = "Отель уже существует"


class InvalidDatesRangeException(NabronirovalException):
    detail = "Дата заезда не может быть позже даты выезда"


class EmptyLocationException(NabronirovalException):
    detail = "Не заполнен адрес"


class EmptyTitleException(NabronirovalException):
    detail = "Не заполнено описание"


class ForeignKeyException(NabronirovalException):
    detail = "Нарушение внешнего ключа"


class ZeroOrNegativePriceException(NabronirovalException):
    detail = "Значение цены должно быть больше нуля"


class ZeroOrNegativeQtyException(NabronirovalException):
    detail = "Значение количества комнат должно быть больше нуля"


class EmptyDataException(NabronirovalException):
    detail = "Должно быть указано хотя бы одно поле для изменения"


class NabronirovalHTTPException(HTTPException):
    status_code = 500
    detail = None

    def __init__(self):
        super().__init__(status_code=self.status_code, detail=self.detail)


class HotelNotFoundHTTPException(NabronirovalHTTPException):
    status_code = 404
    detail = "Отель не найден"


class UserNotFoundHTTPException(NabronirovalHTTPException):
    status_code = 404
    detail = "Пользователь не найден"


class RoomNotFoundHTTPException(NabronirovalHTTPException):
    status_code = 404
    detail = "Номер не найден"


class FacilityAlreadyExistsException(NabronirovalException):
    detail = "Удобство с таким описанием уже было создано ранее"


class IncorrectPasswordHTTPException(NabronirovalHTTPException):
    status_code = 401
    detail = "Некорректный пароль или email"


class UserAlreadyExistsHTTPException(NabronirovalHTTPException):
    status_code = 409
    detail = "Пользователь с такой почтой уже зарегистрирован"


class InvalidDatesRangeHTTPException(NabronirovalHTTPException):
    status_code = 401
    detail = "Дата заезда должна быть раньше даты выезда"


class NoFreeRoomsLeftHTTPException(NabronirovalHTTPException):
    status_code = 400
    detail = "Не осталось свободных номеров"


class PasswordRequiredHTTPException(NabronirovalHTTPException):
    status_code = 400
    detail = "Не заполнен пароль"


class LogoutHTTPException(NabronirovalHTTPException):
    status_code = 400
    detail = "Токен отсутствует. Logout не требуется"


class EmptyTitleHTTPException(NabronirovalHTTPException):
    status_code = 400
    detail = "Не заполнено описание удобства"


class EmptyTitleHotelHTTPException(NabronirovalHTTPException):
    status_code = 400
    detail = "Не заполнено название отеля"


class EmptyTitleRoomHTTPException(NabronirovalHTTPException):
    status_code = 400
    detail = "Не заполнено название номера"


class FacilityAlreadyExistsHTTPException(NabronirovalHTTPException):
    status_code = 400
    detail = "Удобство с таким названием уже было создано ранее"


class IncorrectExtensionHTTPException(NabronirovalHTTPException):
    status_code = 400
    detail = (f"Некорректное расширение файла. Можно загружать только файлы:"
              f" jpg, jpeg, png, gif, bmp")


class SizeTooLargeHTTPException(NabronirovalHTTPException):
    status_code = 400
    detail = "Слишком большой размер файла (Max: 10MB)"


class ForeignKeyBookingsHTTPException(NabronirovalHTTPException):
    status_code = 400
    detail = "у Номера уже есть бронирования. Перед удалением номера необходимо удалить бронь(и)"


class ForeignKeyFacilityHTTPException(NabronirovalHTTPException):
    status_code = 400
    detail = "Введен id несуществующего удобства"


class ZeroOrNegativePriceHTTPException(NabronirovalHTTPException):
    status_code = 400
    detail = "Цена должно быть больше нуля"


class ZeroOrNegativeQtyHTTPException(NabronirovalHTTPException):
    status_code = 400
    detail = "Количество комнат должно быть больше нуля"


class EmptyLocationHTTPException(NabronirovalHTTPException):
    status_code = 400
    detail = "Не заполнен адрес отеля"


class HotelAlreadyExistsHTTPException(NabronirovalHTTPException):
    status_code = 400
    detail = "Отель c таким названием уже существует"


class EmptyDataHTTPException(NabronirovalHTTPException):
    status_code = 400
    detail = "Должно быть указано хотя бы одно поле для изменения"


class ForeignKeyHotelHTTPException(NabronirovalHTTPException):
    status_code = 400
    detail = "Нельзя удалить отель у которого есть номера, бронирования"


class MandatoryFieldsHTTPException(NabronirovalHTTPException):
    status_code = 400
    detail = "Не заполнены обязательные поля"
