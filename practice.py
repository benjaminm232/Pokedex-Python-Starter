# ============================================================
# Python Exam: Store Orders
# Name: ______________________    Date: ______________
# ============================================================
# Write your code in the space under each question.
# Use print() so your output is visible.
#
# "data" is a list of 9 orders. Each order is a dictionary with a
# "name" and a list of "items". Each item is a dictionary.

data = [
    {"name": "Order 1", "items": [
        {"sku": "A1", "price": 89.99, "weight": "2.5", "tags": ["fragile", "electronics"]},
        {"sku": "A2", "price": 24.5, "weight": "12", "tags": ["heavy"]},
    ]},
    {"name": "Order 2", "items": [
        {"sku": "B1", "price": 12.0, "weight": "0.4", "tags": ["perishable"]},
    ]},
    {"name": "Order 3", "items": [
        {"sku": "C1", "price": 35.0, "weight": "1.2", "tags": ["fragile"]},
        {"sku": "C2", "price": 18.75, "weight": "8", "tags": ["gift", "heavy"]},
    ]},
    {"name": "Order 4", "items": [
        {"sku": "D1", "price": 249.0, "weight": "5.1", "tags": ["electronics", "fragile"]},
        {"sku": "D2", "price": 9.99, "tags": ["gift"]},
        {"sku": "D3", "price": 15.0, "weight": "0.3", "tags": ["perishable", "gift"]},
    ]},
    {"name": "Order 5", "items": [
        {"sku": "E1", "price": 55.0, "weight": "20", "tags": ["heavy"]},
    ]},
    {"name": "Order 6", "items": [
        {"sku": "F1", "price": 7.5, "weight": "0.1", "tags": ["gift"]},
        {"sku": "F2", "price": 129.0, "tags": ["electronics"]},
    ]},
    {"name": "Order 7", "items": [
        {"sku": "G1", "price": 42.0, "weight": "3.3", "tags": ["fragile", "gift"]},
        {"sku": "G2", "price": 19.99, "weight": "6", "tags": ["heavy", "perishable"]},
        {"sku": "G3", "price": 3.5, "weight": "0.2", "tags": ["perishable"]},
    ]},
    {"name": "Order 8", "items": [
        {"sku": "H1", "price": 300.0, "weight": "15", "tags": ["electronics", "fragile", "heavy"]},
    ]},
    {"name": "Order 9", "items": [
        {"sku": "I1", "price": 22.0, "weight": "1.0", "tags": ["gift"]},
        {"sku": "I2", "price": 64.0, "weight": "9.5", "tags": ["heavy", "fragile"]},
    ]},
]


# ------------------------------------------------------------
# Q1. Filtering and counting (nested lists)
# Print the order name, sku, and price of every item with a
# price greater than 50. Then print how many items there were.
# ------------------------------------------------------------

""" count = 0

for order in data:
    for item in order["items"]:
        if item["price"] > 50:
            print(order["name"], item["sku"], item["price"])
            count += 1

print(count)
 """

# ------------------------------------------------------------
# Q2. Accumulator
# Calculate and print the average "weight" of all the items.
# Round the answer to 2 decimal places.
# Hint: look closely at the "weight" values. Does every item
# have a weight? What type of data is weight stored as?
# ------------------------------------------------------------

""" total_weight = 0
thing_count = 0

for order in data:
    for item in order["items"]:
        if "weight" in item:
            total_weight += float(item["weight"])
            thing_count += 1

average_weight = total_weight / thing_count
print(round(average_weight, 2)) """

# ------------------------------------------------------------
# Q3. Finding the maximum
# Print the sku of the most expensive item, its price, and the
# name of the order it belongs to.
# ------------------------------------------------------------

e_sku = None
e_price = 0
e_order = None

for order in data:
    for item in order["items"]:
        if item["price"] > e_price:
            e_sku = item["sku"]
            e_price = item["price"]
            e_order = order["name"]

print(e_sku, e_price, e_order)


# ------------------------------------------------------------
# Q4. Counting with a dictionary
# Each item has a "tags" list (for example, ["fragile", "gift"]).
# Build a dictionary that counts how many times each tag
# appears across ALL the items in ALL the orders.
# Print the dictionary at the end.
# ------------------------------------------------------------