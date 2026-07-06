# Nutrient Density & Macro-Micro Profiling (EDA & Visualization)
USDA Food Dataset Analysis using python and powerbi

USDA Foundation Foods: Interactive Nutritional Density & Macro Profiling
Dataset Link - https://fdc.nal.usda.gov/download-datasets

An end-to-end data analytics project leveraging Python for relational data consolidation and feature engineering, paired with an interactive Power BI dashboard to map the efficiency frontier of global food resources.

Executive Interactive Dashboard
Final Dashboard Status
<img width="823" height="622" alt="image" src="https://github.com/user-attachments/assets/36d6df99-f0d6-403b-9d41-97b7c49c1a46" />


Core Analytical Insights --
The Efficiency Frontier: Charting the custom feature-engineered index against energy baselines uncovers a clear negative correlation. The upper-left quadrant exposes low-calorie powerhouse clusters (such as lean finfish and dark greens) providing optimal nutrient density per unit of energy.
Macronutrient Asymmetry: Absolute volume aggregations reveal that while Legumes lead standard protein delivery scales, Dairy and Seed products introduce highly dense, lipid-heavy profiles that shift their positions down the efficiency axis.
Outlier Dynamics: The dataset includes an extreme absolute macro-cap of 80g of protein per 100g. Programmatic density evaluations peak at a score of 5.04K due to low-moisture spice profiles, requiring precise visual filtering constraints (capping the visual scope to a score of 10) to map day-to-day dietary baselines clearly.

Data Engineering Lifecycle & Architecture

Data Consolidation & Wide-Matrix Transformation (Python) -- 
The raw source data distributed by the USDA presents chemical observations vertically in a strict relational Long Format across separate entities (`food`, `food_category`, `nutrient`, `food_nutrient`). 

I developed an automated data processing pipeline using Pandas and NumPy to:
Resolve structural attribute names and map category definitions using left and inner relational joins.
Execute an aggregation pivot matrix on over 170,000 text observation rows, flattening the architecture horizontally into a single wide dataset comprising 76,036 unique, standardized foods.
Handle missing data points programmatically by zero-filling missing nutrient amounts to ensure matrix mathematical continuity.

Feature Engineering: The Nutrient Density Score
To mathematically capture true nutritional value relative to its caloric cost, I engineered a composite evaluation index:
$$Nutrient\_Density\_Score = \left( \frac{\text{Protein (g)} + \text{Total Dietary Fiber (g)} + \text{Scaled Calcium (g)} + \text{Scaled Iron (g)}}{\text{Energy (kcal)} + 1} \right) \times 100$$

Note: Micronutrients quantified in milligrams (Calcium, Iron) were programmatically scaled to grams to preserve index weights without skewing the core equation.

Dashboard Architecture & Technical Implementation -- 
Data Engine Integration: Cleaned analytical wide-format extracts exported directly from Python into Power BI Desktop via optimized flat CSV matrix layouts.
Advanced Aggregation Control: Configured explicit distinct counting models (`Count of fdc_id`) to bypass default summation traps on non-additive primary identity attributes.
Granular Domain Constraints: Implemented targeted contextual visual filters on the Scatter Matrix (`Average of Energy > 10 kcal` and `Nutrient Density Score < 25`) to remove skewed zero-calorie background configurations and display readable categorical clusters.

 How to Run the Project
1. Clone this repository.
2. Download the source dataset from FoodData Central (April 2026 Release).
3. Execute the Python script: `python notebooks_or_scripts/data_pipeline_and_engineering.py`
4. Open the `.pbix` file in Power BI Desktop and refresh the data source paths to your local drive.
