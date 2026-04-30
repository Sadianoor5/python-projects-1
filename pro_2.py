import pandas as pd
class Ingredient:
    def __init__(self, name, quantity):
        self.name = name
        self.quantity = quantity
    def use_item(self, amount):
        self.quantity -= amount
df = pd.read_csv("morning_stock.csv")
df = df.rename(columns={"Qty_kg": "Current_Quantity"})
coffee_row = df[df["Ingredient"] == "Coffee Beans"]
coffee = Ingredient(coffee_row["Ingredient"], coffee_row["Current_Quantity"])
coffee.use_item(2.5)
df.loc[df["Ingredient"] == "Coffee Beans", "Current_Quantity"] = coffee.quantity
df.to_csv("evening_stock.csv", index=False)