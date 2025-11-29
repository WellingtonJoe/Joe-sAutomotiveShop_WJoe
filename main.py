# main.py

import customer
import car
import service_quote

def main():
    print("=== Joe's Automotive Shop Service Quote System ===\n")

    # 1. Get customer information
    name = input("Enter customer name: ")
    address = input("Enter customer address: ")
    phone = input("Enter customer phone number: ")

    cust = customer.Customer(name, address, phone)

    # 2. Get car information
    print("\nEnter car information:")
    make = input("  Make  (e.g., Mercedes, BMW, Porsche): ")
    model = input("  Model (e.g., C300, 3-Series, 911): ")
    year = input("  Year  (e.g., 2019): ")

    car_obj = car.Car(make, model, year)

    # 3. Get service cost information
    print("\nEnter estimated charges:")
    parts = float(input("  Parts charges ($): "))
    labor = float(input("  Labor charges ($): "))

    # Optional: let user override tax rate
    tax_choice = input("Use default sales tax rate of 7%? (y/n): ").strip().lower()
    if tax_choice == 'n':
        tax_rate = float(input("  Enter sales tax rate as a decimal (e.g., 0.0825 for 8.25%): "))
        quote = service_quote.ServiceQuote(parts, labor, tax_rate)
    else:
        quote = service_quote.ServiceQuote(parts, labor)  # default 7%

    # 4. Display the quote
    print("\n==============================================")
    print("           SERVICE QUOTE SUMMARY")
    print("==============================================")
    print(cust)
    print("\nCar Information:")
    print(car_obj)
    print("\nCharges:")
    print(quote)
    print("==============================================")

if __name__ == "__main__":
    main()
