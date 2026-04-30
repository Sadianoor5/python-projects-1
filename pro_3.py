import pandas as pd
class RescuePet:
    def __init__(self, Name, species, Age):
        self.Name = Name
        self.species = species
        self.Age = Age
        self.is_adopted = False
    def process_adoption(self):
        self.is_adopted = True
df1 = pd.read_csv("shelter_A.csv")
df2 = pd.read_csv("shelter_B.csv")
df = pd.concat([df1, df2], ignore_index=True)
df = df.dropna()
dogs = df[df["Animal_Type"] == "dog"]
dog_row = dogs.iloc[0]
pet = RescuePet(dog_row["Pet_Name"], dog_row["Animal_Type"], dog_row["Age_Years"])
pet.process_adoption()
adopted_data = pd.DataFrame([{
    "Pet_Name": pet.Name,
    "Animal_Type": pet.species,
    "Age_Years": pet.Age,
    "Adopted": pet.is_adopted
}])
file_name = "successful_adoptions.csv"
