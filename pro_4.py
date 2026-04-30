import pandas as pd
class Product:
    def __init__(self, prod_id, price):
        self.prod_id = prod_id
        self.price = price
    def apply_discount(self, percent_off):
        self.price = self.price * (1 - percent_off / 100)
df = pd.read_csv("products.csv")
df["Category"] = df["Category"].str.capitalize()
electronics = df[df["Category"] == "Electronics"].copy()
for i, row in electronics.iterrows():
    product = Product(row["Product_ID"], row["Price"])
    product.apply_discount(20)
    electronics.at[i, "Price"] = product.price
electronics["Promo_Active"] = "Yes"
electronics.to_excel("holiday_promos.xlsx", index=False)
print("discount applied")