import json

# Step 1: Read JSON file
with open('data.json', 'r') as file:
    data = json.load(file)

# Step 2: Print the raw data
print("Raw JSON data:")
print(data)

# Step 3: Clean / transform the data
cleaned_data = []

for row in data:
    # Fix amount
    amount = row.get("amount")
    if amount is None or amount < 0:
        amount = 0
    
    # Fix status
    status = row.get("status", "").lower()

    cleaned_row = {
        "order_id": row["order_id"],
        "customer": row["customer"],
        "amount": amount,
        "status": status
    }

    cleaned_data.append(cleaned_row)

print("\nCleaned data:")
print(cleaned_data)
import json
import csv

# Step 1: Read JSON file
with open('data.json', 'r') as file:
    data = json.load(file)

# Step 2: Print the raw data
print("Raw JSON data:")
print(data)

# Step 3: Clean / transform the data
cleaned_data = []

for row in data:
    # Fix amount
    amount = row.get("amount")
    if amount is None or amount < 0:
        amount = 0
    
    # Fix status
    status = row.get("status", "").lower()

    cleaned_row = {
        "order_id": row["order_id"],
        "customer": row["customer"],
        "amount": amount,
        "status": status
    }

    cleaned_data.append(cleaned_row)

print("\nCleaned data:")
print(cleaned_data)

# Step 4: Write cleaned data to CSV
with open('clean_orders.csv', 'w', newline='') as csvfile:
    writer = csv.DictWriter(csvfile, fieldnames=["order_id", "customer", "amount", "status"])
    writer.writeheader()
    writer.writerows(cleaned_data)

print("\nCSV file 'clean_orders.csv' has been created!")
