# Smart Delivery Management System

A simple Python console application designed to manage shipments, delivery addresses, and shipment tracking.

## Project Overview

The Smart Delivery Management System allows users to enter shipment information, manage delivery addresses, calculate estimated delivery costs, and search for shipments using tracking codes.

## Features

- **Delivery Address Management:** Store city, street, and building number.
- **Shipment Management:** Create and store shipment information.
- **Data Validation:** Validate shipment descriptions, weights, and delivery fees.
- **Estimated Cost Calculation:** Calculate the shipment cost based on weight and delivery fee.
- **Shipment Searching:** Search for shipments using tracking codes.
- **Indexer Implementation:** Access stored shipments using indexes.
- **Address Copy Behavior:** Demonstrate copying address data into a separate object.

## Project Structure

```text
Smart-Delivery-Management-System/
│
├── Smart_Delivery.py
└── README.md
```

## Technologies Used

- Python 3
- Object-Oriented Programming (OOP)

## How to Run

1. Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
```

2. Open the project folder:

```bash
cd Smart-Delivery-Management-System
```

3. Run the application:

```bash
python Smart_Delivery.py
```

## Cost Calculation

The estimated shipment cost is calculated using:

```text
Estimated Cost = Delivery Fee + (Weight × 5)
```

## Example Output

Searching for an existing shipment:

```text
Enter Tracking Code to search: SH-101
Shipment found: SH-101 - Laptop
```

Searching for a shipment that does not exist:

```text
Shipment not found
```

Address copy behavior:

```text
===== Address Copy Behavior =====
Original Address: Cairo, Nasr Street, 15
Copied Address: Alexandria, Nasr Street, 15
```

## Author

**Tasneem Ahmed Ismail**

## Project Type

Object-Oriented Programming Assignment – Assignment 01
