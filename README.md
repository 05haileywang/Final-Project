# ECON 3916 Final Project: Predicting Daily Car Traffic into Manhattan

Hailey Wang

- Dashboard: https://econ3916midtermproject-esedyvbjyvrn9s5jlchvwt.streamlit.app/
- Video: https://youtu.be/pxIrFoHdmaI
- Notebook: final_project_starter.ipynb

## 1. Prediction Question

Can we predict the number of 2-axle passenger cars entering Manhattan each day using the facility, the day of the week, and whether congestion pricing was in effect?

This is a prediction question, not a causal one. I am trying to forecast daily traffic for days the model was not tested on. The outcomes in the difference in traffic volumes should be interpreted as correlation, not causation.

## 2. Stakeholder

The Metropolitan Transportation Authority (MTA) could use these predictions to plan staffing and resources at each crossing.

## 3. Data

Dataset: MTA Bridges and Tunnels Hourly Crossings: Beginning 2019, from New York State Open Data (https://data.ny.gov/Transportation/MTA-Bridges-and-Tunnels-Hourly-Crossings-Beginning/ebfx-2m7v/about_data). I downloaded it on November 23, 2026.

I filtered the data to:
- 2-axle passenger cars going toward Manhattan
- Three crossings: Queens Midtown Tunnel and Hugh L. Carey Tunnel (both go into the Congestion Relief Zone) and Henry Hudson Bridge (goes into Manhattan outside the zone)
- January 5, 2024 to January 4, 2026 (one year before and one year after congestion pricing started on January 5, 2025)

I added up the hourly counts into daily totals, which gives 2,193 rows (731 days for each crossing). Both files are in the `data` folder. The daily file is used for the models. The hourly file is only used to check for missing hours.

About 2.85% of the expected hourly records are missing, mostly overnight at the Hugh L. Carey Tunnel. I acknowledge that some hourly observations were missing, potentially overestimating the reduction in traffic volumes.

## 4. Models and Results

I compared a linear regression and a random forest using an 80/20 train/test split and 5-fold cross-validation on the training set. The metric is RMSE (lower is better).

| Model | CV RMSE | Test RMSE | 95% bootstrap CI |
|---|---|---|---|
| Linear regression | 4,023 | 4,118 | 3,598 to 4,674 |
| Random forest | 3,964 | 4,145 | 3,598 to 4,760 |

The two models performed about the same, and their confidence intervals overlap a lot, so I chose the linear regression because it is simpler and easier to explain.

For a single prediction, the dashboard shows a 90% prediction interval of about 6,695 cars below to 5,296 cars above the predicted value. When I tested it on held-out data, it covered 85.9% of actual values, which is a little below 90%, so the interval is slightly too narrow.

## 5. How to Run

1. Clone the repository:
   ```
   git clone https://github.com/05haileywang/Final-Project.git
   cd Final-Project
   ```
2. Install the packages:
   ```
   pip install -r requirements.txt
   ```
3. Open `final_project_starter.ipynb` and run all cells. The last cell prints a test RMSE of 4,117.65 for the linear regression.
4. To run the dashboard locally: `streamlit run app.py`

If you use Google Colab, run the clone and install commands in a cell with `!` in front of them, then `%cd Final-Project`.

I used Python 3.13, and `random_state=42`, so the results should be reproducible.

## 6. Files

- `final_project_starter.ipynb`: the full analysis (EDA, models, interval, saving the model)
- `app.py`: the Streamlit dashboard
- `model.pkl`: the trained linear regression model
- `app_numbers.json`: the column names, default values, and prediction interval that the dashboard uses
- `requirements.txt`: package versions
- `data/`: the daily and hourly data files
- `figures/`: the figures from the notebook

## 7. Limitations

- I split the data randomly instead of by date, so the test does not show how well the model predicts future days.
- The model does not include months or holidays, even though traffic is lower in the winter, so predictions may be less accurate in winter and around holidays.
- If congestion pricing rules change, a crossing closes, or commuting patterns change, the model would need to be retrained.
- To catch problems, I would compare predicted and actual traffic each week and retrain the model if more actual values start falling outside the interval.
