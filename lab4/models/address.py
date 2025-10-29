class Address:
    """Класс для представления адреса (композиция)"""

    def __init__(self, street: str, city: str, postal_code: str, country: str):
        self._street = street
        self._city = city
        self._postal_code = postal_code
        self._country = country

    @property
    def street(self) -> str:
        return self._street

    @street.setter
    def street(self, value: str):
        self._street = value

    @property
    def city(self) -> str:
        return self._city

    @city.setter
    def city(self, value: str):
        self._city = value

    @property
    def postal_code(self) -> str:
        return self._postal_code

    @postal_code.setter
    def postal_code(self, value: str):
        self._postal_code = value

    @property
    def country(self) -> str:
        return self._country

    @country.setter
    def country(self, value: str):
        self._country = value

    def __str__(self):
        return f"{self._street}, {self._city}, {self._postal_code}, {self._country}"

    def to_dict(self):
        return {
            'street': self._street,
            'city': self._city,
            'postal_code': self._postal_code,
            'country': self._country
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            street=data['street'],
            city=data['city'],
            postal_code=data['postal_code'],
            country=data['country']
        )
