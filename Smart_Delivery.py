class DeliveryAddress:

    def __init__(self, city, street, buildingNumber):
        self.City = city
        self.Street = street
        self.BuildingNumber = buildingNumber

    def GetFullAddress(self):
        return f"{self.City}, {self.Street}, {self.BuildingNumber}"


class Shipment:

    def __init__(self, trackingCode, description, weight, deliveryFee, destination):
        self.__trackingCode = trackingCode

        self.__description = ""
        self.Description = description

        self.__weight = 0
        self.Weight = weight

        self.__deliveryFee = 0
        self.DeliveryFee = deliveryFee

        self.__destination = None
        self.Destination = destination

    @property
    def TrackingCode(self):
        return self.__trackingCode

    @property
    def Description(self):
        return self.__description

    @Description.setter
    def Description(self, value):
        if value is not None and value.strip() != "":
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

    @DeliveryFee.setter
    def DeliveryFee(self, value):
        if value > 0:
            self.__deliveryFee = value
        else:
            print("Invalid Delivery Fee")

    @property
    def Destination(self):
        return self.__destination

    @Destination.setter
    def Destination(self, value):
        if isinstance(value, DeliveryAddress) and value.GetFullAddress().replace(",", "").strip() != "":
            self.__destination = value
        else:
            print("Invalid Destination")

    @property
    def EstimatedCost(self):
        return self.DeliveryFee + (self.Weight * 5)

    def UpdateDeliveryFee(self, newFee):
        if newFee > 0:
            self.DeliveryFee = newFee
            print("Delivery Fee Updated Successfully")
        else:
            print("Invalid Delivery Fee")

    def _GetTypeName(self):
        return "Shipment"

    def _PrintExtraDetails(self):
        pass

    def PrintShipment(self):
        print(self._GetTypeName())
        print()
        print("Tracking Code   :", self.TrackingCode)
        print("Description     :", self.Description)
        print("Weight          :", self.Weight, "KG")
        print("Delivery Fee    :", self.DeliveryFee, "EGP")
        if self.Destination is not None:
            print("Destination     :", self.Destination.GetFullAddress())
        self._PrintExtraDetails()
        print("Estimated Cost  :", self.EstimatedCost, "EGP")


class StandardShipment(Shipment):

    def __init__(self, trackingCode, description, weight, deliveryFee, destination):
        super().__init__(trackingCode, description, weight, deliveryFee, destination)

    def _GetTypeName(self):
        return "Standard Shipment"


class ExpressShipment(Shipment):

    def __init__(self, trackingCode, description, weight, deliveryFee, destination, extraFee):
        super().__init__(trackingCode, description, weight, deliveryFee, destination)
        self.__extraFee = 0
        self.ExtraFee = extraFee

    @property
    def ExtraFee(self):
        return self.__extraFee

    @ExtraFee.setter
    def ExtraFee(self, value):
        if value >= 0:
            self.__extraFee = value
        else:
            print("Invalid Extra Fee")

    @property
    def EstimatedCost(self):
        return self.DeliveryFee + (self.Weight * 5) + self.ExtraFee

    def _GetTypeName(self):
        return "Express Shipment"

    def _PrintExtraDetails(self):
        print("Extra Fee       :", self.ExtraFee, "EGP")


class InternationalShipment(Shipment):

    def __init__(self, trackingCode, description, weight, deliveryFee, destination,
                 destinationCountry, customsFee):
        super().__init__(trackingCode, description, weight, deliveryFee, destination)

        self.__destinationCountry = ""
        self.DestinationCountry = destinationCountry

        self.__customsFee = 0
        self.CustomsFee = customsFee

    @property
    def DestinationCountry(self):
        return self.__destinationCountry

    @DestinationCountry.setter
    def DestinationCountry(self, value):
        if value is not None and value.strip() != "":
            self.__destinationCountry = value
        else:
            print("Invalid Destination Country")

    @property
    def CustomsFee(self):
        return self.__customsFee

    @CustomsFee.setter
    def CustomsFee(self, value):
        if value >= 0:
            self.__customsFee = value
        else:
            print("Invalid Customs Fee")

    @property
    def EstimatedCost(self):
        return self.DeliveryFee + (self.Weight * 5) + self.CustomsFee

    def _GetTypeName(self):
        return "International Shipment"

    def _PrintExtraDetails(self):
        print("Destination Country :", self.DestinationCountry)
        print("Customs Fee         :", self.CustomsFee, "EGP")


class DeliveryCenter:

    CAPACITY = 20

    def __init__(self, centerName=""):
        self.CenterName = centerName
        self.__shipments = [None] * DeliveryCenter.CAPACITY

    def __getitem__(self, index):
        if 0 <= index < DeliveryCenter.CAPACITY:
            return self.__shipments[index]
        return None

    def __setitem__(self, index, shipment):
        if 0 <= index < DeliveryCenter.CAPACITY:
            self.__shipments[index] = shipment

    def AddShipment(self, shipment):
        for i in range(DeliveryCenter.CAPACITY):
            if self.__shipments[i] is None:
                self.__shipments[i] = shipment
                return True
        return False

    def RemoveShipment(self, trackingCode):
        for i in range(DeliveryCenter.CAPACITY):
            s = self.__shipments[i]
            if s is not None and s.TrackingCode == trackingCode:
                self.__shipments[i] = None
                return True
        return False

    def PrintAllShipments(self):
        line = "=" * 45
        print("\n" + line)
        print("Delivery Center :", self.CenterName)
        print(line)

        for i in range(DeliveryCenter.CAPACITY):
            shipment = self.__shipments[i]
            if shipment is not None:
                shipment.PrintShipment()
                print("\n" + "-" * 45 + "\n")


def ReadText(message):
    value = input(message)
    while value.strip() == "":
        print("Invalid input, cannot be empty")
        value = input(message)
    return value


def ReadPositive(message):
    value = float(input(message))
    while value <= 0:
        print("Invalid input, must be greater than 0")
        value = float(input(message))
    return value


def ReadNonNegative(message):
    value = float(input(message))
    while value < 0:
        print("Invalid input, must be 0 or more")
        value = float(input(message))
    return value


def ReadAddress():
    print("Enter Delivery Address")
    city = ReadText("Enter City: ")
    street = ReadText("Enter Street: ")
    buildingNumber = int(ReadPositive("Enter Building Number: "))
    return DeliveryAddress(city, street, buildingNumber)


def ReadCommonData():
    code = ReadText("Enter Tracking Code: ")
    description = ReadText("Enter Description: ")
    weight = ReadPositive("Enter Weight: ")
    fee = ReadPositive("Enter Delivery Fee: ")
    address = ReadAddress()
    return code, description, weight, fee, address


def AddToCenter(center, shipment):
    if center.AddShipment(shipment):
        print("Shipment Added Successfully.")
    else:
        print("Delivery Center is Full.")


def main():

    center = DeliveryCenter()
    center.CenterName = ReadText("Enter Delivery Center Name: ")

    print("\n--- Standard Shipment ---")
    code, desc, weight, fee, address = ReadCommonData()
    standard = StandardShipment(code, desc, weight, fee, address)

    print("\n--- Express Shipment ---")
    code, desc, weight, fee, address = ReadCommonData()
    extraFee = ReadNonNegative("Enter Extra Fee: ")
    express = ExpressShipment(code, desc, weight, fee, address, extraFee)

    print("\n--- International Shipment ---")
    code, desc, weight, fee, address = ReadCommonData()
    country = ReadText("Enter Destination Country: ")
    customsFee = ReadNonNegative("Enter Customs Fee: ")
    international = InternationalShipment(code, desc, weight, fee, address, country, customsFee)

    print()
    AddToCenter(center, standard)
    AddToCenter(center, express)
    AddToCenter(center, international)

    center.PrintAllShipments()

    searchCode = input("\nEnter Tracking Code to Search: ")
    found = False
    for i in range(DeliveryCenter.CAPACITY):
        shipment = center[i]
        if shipment is not None and shipment.TrackingCode == searchCode:
            print()
            shipment.PrintShipment()
            found = True
            break
    if not found:
        print("Shipment not found")

    removeCode = input("\nEnter Tracking Code to Remove: ")
    if center.RemoveShipment(removeCode):
        print("Shipment Removed Successfully.")
    else:
        print("Shipment not found.")

    print("\nRemaining Shipments:")
    center.PrintAllShipments()

    input("\nPress Enter to exit...")


if __name__ == "__main__":
    main()