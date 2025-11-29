# customer.py

class Customer:
    """Represents a customer of Joe's Automotive Shop."""

    def __init__(self, name, address, phone):
        self.__name = name
        self.__address = address
        self.__phone = phone

    # Accessors (getters)
    def get_name(self):
        return self.__name

    def get_address(self):
        return self.__address

    def get_phone(self):
        return self.__phone

    # Mutators (setters) – optional, but useful
    def set_name(self, name):
        self.__name = name

    def set_address(self, address):
        self.__address = address

    def set_phone(self, phone):
        self.__phone = phone

    def __str__(self):
        return (f"Customer Name : {self.__name}\n"
                f"Address       : {self.__address}\n"
                f"Phone         : {self.__phone}")
