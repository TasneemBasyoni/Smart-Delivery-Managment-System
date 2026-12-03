# Smart Delivery Management System
**Assignment 02 - Object Oriented Programming**
- Student: Tasneem Ahmed Ismail Ali Basyoni
- Code: 25020078
- Faculty of Engineering, Communication Engineering, Benha National University
- Supervisor: Dr. Shimaa Yosry
## About the Project
A console application written in Python that manages shipments in a delivery center. It is a refactored version of Assignment 01 and now supports three shipment types using inheritance.
## Requirements
- Python 3.8 or later
- No external libraries
## How to Run
```
python Assignment02_OOP.py
```
## Classes
### DeliveryAddress
Stores the city, street and building number, and returns the full address with `GetFullAddress()`.
### Shipment (base class)
Properties: `TrackingCode`, `Description`, `Weight`, `DeliveryFee`, `Destination`.
Validation rules:
- Description cannot be empty or whitespace.
- Weight must be greater than 0.
- DeliveryFee must be greater than 0.
- Destination must be a valid `DeliveryAddress`.
Members:
- `EstimatedCost`: `DeliveryFee + (Weight * 5)`
- `UpdateDeliveryFee(newFee)`
- `PrintShipment()`
The fields are private and are accessed only through properties.
### StandardShipment
Inherits from `Shipment` with no extra properties.
### ExpressShipment
Inherits from `Shipment` and adds `ExtraFee` (must be 0 or more).
`EstimatedCost = DeliveryFee + (Weight * 5) + ExtraFee`
### InternationalShipment
Inherits from `Shipment` and adds:
- `DestinationCountry` (cannot be empty or whitespace)
- `CustomsFee` (must be 0 or more)
`EstimatedCost = DeliveryFee + (Weight * 5) + CustomsFee`
### DeliveryCenter
Holds a `CenterName` and a private array that stores up to 20 shipments.
- Indexer (`center[i]`) to get or set a shipment by position
- `AddShipment(shipment)`: adds to the first empty slot, returns `False` if the center is full
- `RemoveShipment(trackingCode)`: removes the shipment and returns `True`, otherwise returns `False`
- `PrintAllShipments()`: prints every shipment in the center
## Program Flow
1. Create a delivery center and read its name.
2. Read the data of one standard, one express and one international shipment.
3. Add the three shipments to the center.
4. Print all shipments.
5. Search for a shipment by tracking code.
6. Remove a shipment by tracking code.
7. Print the remaining shipments.
## Sample Data
| Type          | Code  | Description  | Weight | Fee | Extra / Customs | Estimated Cost |
|---------------|-------|--------------|--------|-----|-----------------|----------------|
| Standard      | SH001 | Laptop       | 3      | 80  | -               | 95             |
| Express       | SH002 | Mobile Phone | 2      | 60  | 30              | 100            |
| International | SH003 | Television   | 8      | 120 | 100             | 260            |