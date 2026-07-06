import numpy as np
import pandas as pd


#Importing necessary data files
food = pd.read_csv("D:\\project\\projects-1\\data\\FoodData_Central_foundation_food_csv_2026-04-30\\FoodData_Central_foundation_food_csv_2026-04-30\\food.csv")
food_category = pd.read_csv("D:\\project\\projects-1\\data\\FoodData_Central_foundation_food_csv_2026-04-30\\FoodData_Central_foundation_food_csv_2026-04-30\\food_category.csv")
food_nutrient = pd.read_csv("D:\\project\\projects-1\\data\\FoodData_Central_foundation_food_csv_2026-04-30\\FoodData_Central_foundation_food_csv_2026-04-30\\food_nutrient.csv",dtype={'footnote': str})
nutrient = pd.read_csv("D:\\project\\projects-1\\data\\FoodData_Central_foundation_food_csv_2026-04-30\\FoodData_Central_foundation_food_csv_2026-04-30\\nutrient.csv")
print("Imported file")


#Checking files qualities
files = {
    "food.csv": food,
    "food_category.csv": food_category,
    "food_nutrient.csv": food_nutrient,
    "nutrient.csv": nutrient
}

for name, df in files.items():
    print(f" File: {name}")
    print(f" Shape: {df.shape[0]} rows x {df.shape[1]} columns")
    print(f" Columns: {list(df.columns)}")
    print("-" * 50)


#Data Preparation
food_category_clean = food_category.rename(columns={'id': 'food_category_id', 'description': 'category_name'})
food_with_cat = pd.merge(
    food[['fdc_id', 'description', 'food_category_id']], 
    food_category_clean[['food_category_id', 'category_name']], 
    on='food_category_id', 
    how='left'
)

nutrient_clean = nutrient.rename(columns={'id': 'nutrient_id', 'name': 'nutrient_name'})
nutrient_values = pd.merge(
    food_nutrient[['fdc_id', 'nutrient_id', 'amount']], 
    nutrient_clean[['nutrient_id', 'nutrient_name', 'unit_name']], 
    on='nutrient_id', 
    how='inner'
)

print("Pivoting data matrix... Reshaping long text facts into a horizontal grid...")
nutrient_pivot = nutrient_values.pivot_table(
    index='fdc_id', 
    columns='nutrient_name', 
    values='amount', 
    aggfunc='mean'
).reset_index().fillna(0)


master_df = pd.merge(
    food_with_cat[['fdc_id', 'description', 'category_name']], 
    nutrient_pivot, 
    on='fdc_id', 
    how='inner'
)

print("Engineering features: Constructing the Nutrient Density Index...")
protein_key = 'Protein'
fat_key = 'Total lipid (fat)'
carb_key = 'Carbohydrate, by difference'
energy_key = 'Energy'


for col in [protein_key, fat_key, carb_key, energy_key]:
    if col not in master_df.columns:
        master_df[col] = 0.0

calcium_col = 'Calcium, Ca' if 'Calcium, Ca' in master_df.columns else None
iron_col = 'Iron, Fe' if 'Iron, Fe' in master_df.columns else None
fiber_col = 'Fiber, total dietary' if 'Fiber, total dietary' in master_df.columns else None

calcium_val = master_df[calcium_col] / 1000 if calcium_col else 0  # scaling mg to g
iron_val = master_df[iron_col] / 1000 if iron_col else 0          # scaling mg to g
fiber_val = master_df[fiber_col] if fiber_col else 0


master_df['Nutrient_Density_Score'] = (
    (master_df[protein_key] + fiber_val + calcium_val + iron_val) / 
    (master_df[energy_key] + 1)
) * 100

print(f"Final Data Matrix Shape: {master_df.shape[0]} foods x {master_df.shape[1]} attributes")

print("\n Top 5 Most Nutrient-Dense Food Categories:")
category_rankings = master_df.groupby('category_name')['Nutrient_Density_Score'].mean().sort_values(ascending=False).head(5)
print(category_rankings.to_string())

print(f"\n Top 5 Highest Protein Foods (per 100g):")
top_protein = master_df[['description', 'category_name', protein_key]].sort_values(by=protein_key, ascending=False).head(5)
print(top_protein.to_string(index=False))

print("\n Macronutrient Breakdown (Average grams per 100g) by Category:")
macro_profile = master_df.groupby('category_name')[[protein_key, fat_key, carb_key]].mean()

macro_profile['Total_Macros'] = macro_profile[protein_key] + macro_profile[fat_key] + macro_profile[carb_key]
print(macro_profile.round(2).to_string())

print("\n Outlier Detection: Top 5 Foods with Exceptionally High Iron Content:")
if iron_col in master_df.columns:
    iron_outliers = master_df[master_df[iron_col] > 0][['description', 'category_name', iron_col]]
    top_iron_outliers = iron_outliers.sort_values(by=iron_col, ascending=False).head(5)
    print(top_iron_outliers.to_string(index=False))

output_csv_path = "D:\\project\\projects-1\\data\\engineered_nutrient_density_master.csv"
master_df.to_csv(output_csv_path, index=False)