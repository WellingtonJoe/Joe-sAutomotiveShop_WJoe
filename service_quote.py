# service_quote.py

class ServiceQuote:
    """Represents a service quote for parts and labor on a car."""

    def __init__(self, parts_charges, labor_charges, tax_rate=0.07):
        self.__parts_charges = parts_charges
        self.__labor_charges = labor_charges
        self.__tax_rate = tax_rate

    # Accessors
    def get_parts_charges(self):
        return self.__parts_charges

    def get_labor_charges(self):
        return self.__labor_charges

    def get_tax_rate(self):
        return self.__tax_rate

    # Mutators
    def set_parts_charges(self, amount):
        self.__parts_charges = amount

    def set_labor_charges(self, amount):
        self.__labor_charges = amount

    def set_tax_rate(self, rate):
        self.__tax_rate = rate

    # Calculations
    def get_sales_tax(self):
        """Sales tax on parts + labor."""
        subtotal = self.__parts_charges + self.__labor_charges
        return subtotal * self.__tax_rate

    def get_total_charges(self):
        """Total = parts + labor + tax."""
        subtotal = self.__parts_charges + self.__labor_charges
        return subtotal + self.get_sales_tax()

    def __str__(self):
        subtotal = self.__parts_charges + self.__labor_charges
        tax = self.get_sales_tax()
        total = self.get_total_charges()

        return (
            f"Service Quote\n"
            f"--------------\n"
            f"Parts Charges : ${self.__parts_charges:,.2f}\n"
            f"Labor Charges : ${self.__labor_charges:,.2f}\n"
            f"Subtotal      : ${subtotal:,.2f}\n"
            f"Sales Tax     : ${tax:,.2f}\n"
            f"Total Due     : ${total:,.2f}"
        )
