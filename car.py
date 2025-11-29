# car.py

class Car:
    """Represents a car serviced at Joe's Automotive Shop."""

    def __init__(self, make, model, year):
        self.__make = make
        self.__model = model
        self.__year = year

    # Accessors
    def get_make(self):
        return self.__make

    def get_model(self):
        return self.__model

    def get_year(self):
        return self.__year

    # Mutators – optional
    def set_make(self, make):
        self.__make = make

    def set_model(self, model):
        self.__model = model

    def set_year(self, year):
        self.__year = year

    def __str__(self):
        return f"{self.__year} {self.__make} {self.__model}"
