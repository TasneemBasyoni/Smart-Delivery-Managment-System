# DeliveryAddress Class

class DeliveryAddress:

    def __init__(self, city, street, buildingNumber):
        self.City = city
        self.Street = street
        self.BuildingNumber = buildingNumber

    def GetFullAddress(self):
        return self.City + ", " + self.Street + ", " + str(self.BuildingNumber)


# Shipment Class

class Shipment:

    def __init__(self, trackingCode, description, weight, deliveryFee, destination):

        self.__trackingCode = trackingCode

        self.__description = ""
        self.Description = description

        self.__weight = 0
        self.Weight = weight

        if deliveryFee > 0:
            self.__deliveryFee = deliveryFee
        else:
            self.__deliveryFee = 0

        self.__destination = destination

    @property
    def TrackingCode(self):
        return self.__trackingCode

    @property
    def Description(self):
        return self.__description

    @Description.setter
    def Description(self, value):
        if value.strip() != "":
            self.__description = value
        else:
            print("Invalid Description")

    @property
    def Weight(self):
        return self.__weight

    @Weight.setter
    def Weight(self, value):
        if value > 0:
            self.__weight = value
        else:
            print("Invalid Weight")

    @property
    def DeliveryFee(self):
        return self.__deliveryFee

    @property
    def Destination(self):
        return self.__destination

    @Destination.setter
    def Destination(self, value):
        if isinstance(value, DeliveryAddress):
            self.__destination = value

    @property
    def EstimatedCost(self):
        return self.__deliveryFee + (self.__weight * 5)

    def UpdateDeliveryFee(self, newFee):

        if newFee > 0:
            self.__deliveryFee = newFee
            print("Delivery Fee Updated Successfully")
        else:
            print("Invalid Delivery Fee")

    def PrintShipment(self):

        print("\n===== Shipment Information =====")
        print("Tracking Code:", self.TrackingCode)
        print("Description:", self.Description)
        print("Weight:", self.Weight)
        print("Delivery Fee:", self.DeliveryFee)
        print("Destination:", self.Destination.GetFullAddress())
        print("Estimated Cost:", self.EstimatedCost)


# DeliveryCenter Class

class DeliveryCenter:

    def __init__(self):
        self.__shipments = [None] * 10

    def __getitem__(self, index):

        if 0 <= index < 10:
            return self.__shipments[index]

        return None

    def __setitem__(self, index, shipment):

        if 0 <= index < 10:
            self.__shipments[index] = shipment

    def AddShipment(self, shipment):

        for i in range(10):

            if self.__shipments[i] is None:
                self.__shipments[i] = shipment
                return True

        return False


# Main Function

def main():

    center = DeliveryCenter()


    for i in range(3):

        print("\nEnter Shipment", i + 1)

        trackingCode = input("Enter Tracking Code: ")

        description = input("Enter Description: ")

        while description.strip() == "":
            print("Invalid Description")
            description = input("Enter Description: ")

        weight = float(input("Enter Weight: "))

        while weight <= 0:
            print("Invalid Weight")
            weight = float(input("Enter Weight: "))

        deliveryFee = float(input("Enter Delivery Fee: "))

        while deliveryFee <= 0:
            print("Invalid Delivery Fee")
            deliveryFee = float(input("Enter Delivery Fee: "))

        print("\nEnter Delivery Address")

        city = input("Enter City: ")
        street = input("Enter Street: ")
        buildingNumber = int(input("Enter Building Number: "))

        address = DeliveryAddress(city, street, buildingNumber)

        shipment = Shipment(
            trackingCode,
            description,
            weight,
            deliveryFee,
            address
        )

        if center.AddShipment(shipment):
            print("Shipment Added Successfully")
        else:
            print("Delivery Center is Full")

    # Print Three Shipments Using Indexer

    print("\n===== All Shipments =====")

    for i in range(3):

        shipment = center[i]

        if shipment is not None:
            shipment.PrintShipment()


    searchCode = input("\nEnter Tracking Code to Search: ")

    found = False

    for i in range(10):

        shipment = center[i]

        if shipment is not None:

            if shipment.TrackingCode == searchCode:
                shipment.PrintShipment()
                found = True
                break

    if not found:
        print("Shipment not found")


    print("\n===== Address Copy Behavior =====")

    address1 = DeliveryAddress("Cairo", "Nasr Street", 15)

    address2 = DeliveryAddress(
        address1.City,
        address1.Street,
        address1.BuildingNumber
    )

    address2.City = "Alexandria"

    print("Original Address:", address1.GetFullAddress())
    print("Copied Address:", address2.GetFullAddress())


    input("\nPress Enter to exit...")


# Run Main

if __name__ == "__main__":
    main()