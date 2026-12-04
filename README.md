# Cognifyz Data Science Internship — Restaurant Data Analysis

## Project Overview
This project analyzes a restaurant dataset containing 9,551 records and 21 original columns. It covers the selected Level 1 and Level 2 tasks of the Cognifyz Data Science Internship.

## Objectives
- Explore and clean the restaurant dataset.
- Summarize restaurant locations, cuisines, ratings, and delivery availability.
- Analyze table booking and online delivery patterns.
- Examine restaurant counts, ratings, and average cost across price ranges.
- Create additional rating and cost categories.



## Dataset
- Records: 9,551
- Original columns: 21
- Missing values found: 9 in `Cuisines`
- Missing-value treatment: replaced missing cuisine values with `Unknown`
- Duplicate records: 0
- Engineered columns: `Rating Category`, `Cost Category`

Place the supplied dataset file named `Dataset (1).csv` in the same folder as `main.py` before running the script.

## Tasks Completed

### Level 1
1. **Data Exploration and Preprocessing**
   - Inspected dataset shape, columns, data types, missing values, duplicates, and numerical summaries.
   - Filled missing values in `Cuisines` with `Unknown`.

2. **Descriptive Analysis**
   - Identified the top 10 cities by restaurant count.
   - Identified the 10 most common cuisine entries.
   - Calculated the average aggregate rating.
   - Counted restaurants with and without online delivery.

3. **Geospatial Analysis**
   - Reviewed latitude and longitude summaries.
   - Created a restaurant-coordinate scatter plot using longitude and latitude.

### Level 2
1. **Table Booking and Online Delivery Analysis**
   - Counted restaurants with and without table booking and online delivery.
   - Compared average ratings across booking and delivery groups.

2. **Price Range Analysis**
   - Counted restaurants in each price range.
   - Calculated average rating and average cost for two by price range.

3. **Feature Engineering**
   - Added `Rating Category` with the categories Low, Average, Good, and Excellent.
   - Added `Cost Category` with the categories Low Cost, Medium Cost, and High Cost.

## Key Findings
- New Delhi has the largest number of restaurants in the dataset (5,473).
- The most common cuisine entry is North Indian (936 records).
- The overall average aggregate rating is approximately 2.67.
- 2,451 restaurants have online delivery; 7,100 do not.
- 1,158 restaurants offer table booking; 8,393 do not.
- Average rating is approximately 3.44 for restaurants with table booking and 2.56 for those without.
- Average rating is approximately 3.25 for restaurants with online delivery and 2.47 for those without.
- Price range 1 contains the largest number of restaurants (4,444).

These are descriptive associations in this dataset and should not be interpreted as proof of cause and effect. Cost values are reported in the dataset's recorded currencies and are not normalized across countries.

## Visualizations
The script creates these image files:
- `restaurant_locations.png`
- `price_range_analysis.png`
- `top_10_cities.png`
- `rating_by_price_range.png`
- `online_delivery_analysis.png`

## Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn

## How to Run
1. Install the required packages:
   ```bash
   python -m pip install pandas numpy matplotlib seaborn
   ```
2. Keep `main.py` and `Dataset (1).csv` in the same project folder.
3. Run:
   ```bash
   python main.py
   ```
4. The analysis output and visualization PNG files will be generated.

## Project Report
A PDF report is available as `Cognifyz_Restaurant_Data_Analysis_Report.pdf`.

## Internship Scope
This repository documents the selected Level 1 and Level 2 tasks. Confirm the internship's official submission instructions and deadline before final submission.
