#  Classes
class Flight_Booking:
    def __init__(self,flight_num,flight_location):
        self.interest_rate ="10"
        self.flight_num =flight_num
        self.flight_location =flight_location
    def create_booking(self):
        print("Booking completed",self.flight_location)

c1 =Flight_Booking("Ek123","Dubai")
c2 =Flight_Booking("EK231","Singapore")

print(c2.create_booking())
print(c1.flight_location)
print(c2.flight_location)
print(c2.interest_rate)
print(c1.interest_rate)

class Flight_Booking_NoInit:
    flight_num ="1"
    flight_location ="Singapore"

c3 = Flight_Booking_NoInit()
c3.flight_location ="Dubai"
c3.flight_num ="2"
print(c3.flight_location)