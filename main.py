from pyscript import display

# String Data Type
restaurant_name = "Itiry"
owner_name = "Aaron Matthew R. Guevarra"

# Integer Data Type
year_since = 2025

# Float Data Type
tax_rate = 0.08

# Boolean Data Type
has_delivery = True
is_dine_in = True
is_takeaway = False

# List Data Types
product_names = ["Fried Chicken", "Oven Baked Mac n Cheese", "Beef Burger"]
beverages = ["Iced Tea", "Coffee", "Milkshake", "Water"]

# Tuple Data Type
business_hours = ("5:00 AM", "8:00 PM")

# Dictionary Data Type
menu = {
    "Fried Chicken": 120,
    "Oven Baked Mac n Cheese": 150,
    "Beef Burger": 100,
    "Iced Tea": 40,
    "Coffee": 50,
    "Milkshake": 70,
    "Water": 30,
}

# Set Data Type
common_allergens = {"nuts", "dairy", "gluten"}

# Display restaurant information
display(restaurant_name, target="name1")
display(f"Owner: {owner_name}", target="owner")
display(f"Since {year_since}", target="since")
display("Menu Pricelist", target="heading1")

# Display menu items (name + price separately)
items = list(menu.items())
for i, (product, price) in enumerate(items, start=1):
    display(product, target=f"prod_name{i}")
    display(f"₱{price}", target=f"prod_price{i}")
