# class Customer:
#      cid
#      acc_no
#      cname
#      phone
#      email_id
#      balance
#   def debit_from():
#      etc etc
#
#   def credit_to():
#      etc etc
#
#   def display_all():
#      etc etc
# Create 2 customers
#    debit (negative) from c1 - 100
#    credit (add) to c2 +100
# c1.display_all
# c2.display_all

# Define the following classes:
# Customer(cid, cname, acc_no, phone,emailID, balance, credit_card=[], debit_card)
# Card(type, card_no, cvv, expiry_date, balance)
# Write a menu-driven main program in Python to define these classes, and create at least 2
# objects for these two classes. The main menu should have:
# 1. Create customer objects
# 2. Create Card objects
# 3. Transfer funds between customer objects
# 4. Assign card objects to customer objects
# 5. Display Customer Info
# 6. Display Card Info
# 7. Commit, open a file in ab mode and commit the data to it
# 8. Exit

import pickle

class Customer:
    def __init__(self):
        self.cid = ""
        self.acc_no = ""
        self.cname = ""
        self.phone = ""
        self.email_id = ""
        self.balance = 0.0
        self.credit_card = []
        self.debit_card = ""

    def add_customer(self):
        self.cid = input("Enter Customer ID: ")
        self.acc_no = input("Enter Account Number: ")
        self.cname = input("Enter Customer Name: ")
        self.phone = input("Enter Customer Phone #: ")
        self.email_id = input("Enter Customer Email: ")

    def debit_from(self, amount):
        self.balance -= amount

    def credit_to(self, amount):
        self.balance += amount

    def display_all_customers(self):
        print("Customer: ", self.cid)
        print("Account Number: ", self.acc_no)
        print("Customer Name: ", self.cname)
        print("Customer Phone #: ", self.phone)
        print("Customer Email: ", self.email_id)
        print("Customer Balance: ", self.balance)
        print("Customer Credit Card(s): ", self.credit_card)
        print("Customer Debit Card: ", self.debit_card)

class Card:
    def __init__(self):
        self.type = ""
        self.card_no = ""
        self.cvv = ""
        self.expiry_date = ""
        self.balance = 0.0

    def add_card(self):
        self.type = input("Enter 'Debit' or 'Credit': ")
        self.card_no = input("Enter your card number: ")
        self.cvv = input("Enter your CVV: ")
        self.expiry_date = input("Enter your expiry date: ")
        self.balance = float(input("Enter any current balance: "))

    def display_all_cards(self):
        print("Card Type:", self.type)
        print("Card Number:", self.card_no)
        print("CVV: ", self.cvv)
        print("Expiration Date:", self.expiry_date)
        print("Balance:", self.balance)

customers = []
cards = []

while True:
    print("1: Create customer")
    print("2: Create card")
    print("3: Transfer funds between customers")
    print("4: Assign a card to a customer")
    print("5: Display customer info")
    print("6: Display card info")
    print("7: Commit to file")
    print("8: Exit")
    option = int(input("Choose an option: "))

    if option == 1:
        c = Customer()
        c.add_customer()
        customers.append(c)
        print("Customer added successfully.")

    elif option == 2:
        cc = Card()
        cc.add_card()
        cards.append(cc)
        print("Card created.")

    elif option == 3:
        cid1 = int(input("Enter Position of Customer ID of 1st Customer to transfer from: "))
        cid2 = int(input("Enter Position of Customer ID of 2nd Customer to transfer to: "))
        amt = float(input("Enter Amount to Transfer: "))

        customers[cid1].debit_from(amt)
        customers[cid2].credit_to(amt)
        print("Transfer complete!")

    elif option == 4:
        cid = int(input("Enter customer position to assign a card (starts at 0): "))
        ccid = int(input("Enter card position: "))
        card_place = cards[ccid]

        if card_place.type == "Debit":
            customers[cid].debit_card = card_place.card_no
        else:
            customers[cid].credit_card.append(card_place.card_no)

    elif option == 5:
        for c in customers:
            c.display_all_customers()

    elif option == 6:
        for cc in cards:
            cc.display_all_cards()

    elif option == 7:
        f1 = open("customer_info.dat", "ab")
        for c in customers:
            pickle.dump(c, f1)
        f1.close

        f2 = open("card_info.dat", "ab")
        for cc in cards:
            pickle.dump(cc, f2)
        f2.close

        print("Data saved!")

    elif option == 8:
        print("Ciao")
        break