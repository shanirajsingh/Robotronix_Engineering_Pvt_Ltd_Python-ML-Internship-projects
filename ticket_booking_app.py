from os  import system as sys

import uuid
import logging

logging.basicConfig(
    filename='ticket_app_operation.log', # name log file ext must be .log
    level=logging.DEBUG, # set the level of logging
    format='%(asctime)s - %(levelname)s - %(message)s') # date and time

seats = {
            "1A": None, "1B": None, "1C": None, "1D": None,
            "2A": None, "2B": None, "2C": None, "2D": None,
            "3A": None, "3B": None, "3C": None, "3D": None,
            "4A": None, "4B": None, "4C": None, "4D": None,
            "5A": None, "5B": None, "5C": None, "5D": None,
        }
bookings = {}
booked_seats = []
while True:
    print('Enter 1 to Book Seat(s)')
    print('Enter 2 to Show Booking Status')
    print('Enter 3 to All Booked Seats')
    print('Enter 4 to Cancel Booked Seat')
    print('Enter 5 for Exit ')
    choice = input('Enter choice : ')
    if choice == '1':
        logging.info(f"User want to book a seat")       
        # sys('clear')
        sys('cls')
        flag = 0
        print("Current Seat Map:")
        for row in range(1, 6):
            row_display = []
            for col in ["A", "B", "C", "D"]:
                seat = f"{row}{col}"
                if seats[seat]:
                    status = seats[seat]
                else:
                    status ="Available"
                #print(status)
                row_display.append(f"{seat} [{status:<9}]")
            print(" | ".join(row_display))

        print("\n*** Book Seat ***")
        

        while(True):
            try:
                seat = input("Enter seat number (e.g., 1A): ").strip().title()
                if seat not in seats:
                    print("Invalid seat number!")
                    logging.warning(f"User enterd '{seat}', which is Invalid seat number!")                    
                    continue

                if seats[seat] is not None:
                    print(f"Seat {seat} is already booked!")
                    logging.info(f"User enterd '{seat}', which is already booked!")
                    continue
                name = input("Enter passenger name: ").strip().title()
                if not name.isalpha():
                    print("Invalid name. Please enter only alphabets.")
                    logging.warning(f"User entered Invalid name '{name}'.")
                    continue
                age = int(input("Enter you age : "))
                
                if flag == 0:
                    pnr = str(uuid.uuid4())[:6]  # Generate a short unique PNR
                    bookings[pnr] = {"passenger": [], "seat": [], "age": []}  # Initialize empty lists
                    flag += 1
                seats[seat] = name
                bookings[pnr]["passenger"].append(name)
                bookings[pnr]["seat"].append(seat)
                bookings[pnr]["age"].append(age)
                print(f"Seat {seat} successfully booked.")

            except Exception as e:
                print(f'Error ===> {e}')
                logging.error(e)
                break
            
            x = input("\n*** Would you like to Book another Seat[Y/N] ***:")
            if "Y" == x.upper():
                continue    
            else:
                print(f"\nSeat(s) {bookings[pnr]['seat']} Successfully booked. '{bookings[pnr]['passenger'][0]}' your PNR Number is {pnr}(*** please note it ***).")
                logging.info(f"Seat(s) '{bookings[pnr]['seat']}' Successfully booked by User Name-'{bookings[pnr]['passenger'][0]}', PNR Number is '{pnr}'.")
                break
        

    elif choice == '2':
        #sys('clear')
        logging.info(f"User want to check booking status")                    
        print('Check Booking Status:')        
        x = input("Enter PNR Number of your bookings:").strip()
        if x in bookings.keys():
            #print(x)
            print(f"*** This '{x}' PNR Number's bookings is ***")
            print(f"| Passenger Name | Age | Seat Number |")
            print("-".center(38,"-"))
            for i,j,k in zip(bookings[x]['passenger'],bookings[x]['age'],bookings[x]['seat']):
                print(f"|{i:^16}|{j:^5}|{k:^13}|")
            print("-".center(38,"-"))
        else:
            print("Invalid PNR Number!")
            logging.warning(f"User entered invalid PNR Number '{x}' for want to check booking status!") 

    elif choice == '3':
        # sys('clear')
        sys('cls')
        logging.info(f"User check all booked seats")                    
        print('All Booked Seats')
        print(f"| Passenger Name | Age | Seat Number | PNR Number |")
        print("-".center(51,"-"))
        for x in bookings.keys():
            for i,j,k in zip(bookings[x]['passenger'],bookings[x]['age'],bookings[x]['seat']):
                print(f"|{i:^16}|{j:^5}|{k:^13}|{x:<12}|")
            print("-".center(51,"-"))
        
    elif choice == '4':
        # sys('clear')
        sys('cls')
        logging.info(f"User want to Cancel a Booked Seat")                    
        print('*** Cancel Booked Seat ***')
        while(True):
            pnr1 = input("Enter PNR Number of your bookings:").strip()
            if pnr1 in bookings.keys():
                print(f"*** By using this '{pnr1}' PNR Number {bookings[pnr1]['seat']} seat(s) were booked. ***")   
            else:
                print("Invalid PNR Number!")
                logging.warning(f"User entered invalid PNR Number '{pnr1}' for want to cancel a booking!")              
                continue
            seat = input("Enter seat number (e.g., 1A): ").strip().title()
            if seat not in seats:
                print("Invalid seat number!")
                logging.warning(f"User entered invalid Seat Number '{seat}' for want to cancel a booking!")              
                continue
            if seats[seat] is  None:
                print(f"Seat {seat} is already Vacant!")
                logging.info(f"User entered already Vacant Seat Number '{seat}' for want to cancel a booking!")              
                continue
            
            if seat in bookings[pnr1]["seat"]:
                index = bookings[pnr1]["seat"].index(seat)  # Find the  index
                del bookings[pnr1]["passenger"][index]
                del bookings[pnr1]["age"][index]
                del bookings[pnr1]["seat"][index]
                seats[seat] = None  
                print(f"*** Seat {seat} has been successfully canceled. ***")
                logging.info(f"Seat '{seat}' has been successfully canceled for this '{pnr1}' PNR Number.")              

                
                if not bookings[pnr1]['passenger']:
                    del bookings[pnr1]
                    logging.info(f"PNR Number '{pnr1}' has been successfully deleted because all seats with this PNR Number is canceled.")              

                    
            else:
                print(f"*** PNR Number and Seat Number are not matching ***")
                logging.warning(f"PNR Number '{pnr1}' and Seat Number '{seat}' are not matching for seat cancelation operation")              

                continue
            x = input("\n*** Would you like to Cancel another Seat[Y/N] ***:")
            if "Y" == x.upper():
                continue    
            else:
                break
     
    elif choice == '5' :
        # sys('clear')
        sys('cls')
        print ('*** Thank You, Visit Again ***')
        logging.info(f"User exit")              

        break
    else:
        print('Choose the correct option from menu')
        logging.warning(f"User entered wrong choice")              

    
