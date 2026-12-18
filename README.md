# ECON 3916 Final Project: Predicting Daily Car Traffic into Manhattan

# Hailey Wang

- **Dashboard:** https://econ3916midtermproject-esedyvbjyvrn9s5jlchvwt.streamlit.app/
- **Video:** https://youtu.be/pxIrFoHdmaI
- **Notebook:** `final_project_starter.ipynb`

**Note:** The video shows an earlier version of my model, which had a test RMSE of 4,118. After recording the video, I added Month as a feature, which improved the test RMSE to 3,529. The numbers in this README, notebook, and report reflect the final version of the model.

## Summary

The MTA could use this model to estimate how many cars will enter Manhattan through three crossings each day. These estimates could help with daily staffing and traffic planning. However, the MTA should look at the prediction range rather than relying on just one number. On a typical day, the model's prediction is off by about 3,500 cars (test RMSE 3,529, 95% CI: 3,011 to 4,091). This is about 620 cars more accurate than a simple average based on each crossing and weekday (95% CI: 409 to 823). For an individual day, actual traffic usually falls between 6,172 cars below and 4,511 cars above the prediction. The model works best when traffic follows its usual patterns, but may become less accurate when something changes, such as a toll increase or drivers switching routes.

## 1. Prediction Question

Can I predict how many 2-axle passenger cars will enter Manhattan each day based on the crossing, day of the week, month, and whether congestion pricing is in effect?

This is a prediction question, not a question about whether congestion pricing caused traffic to decrease. I want to see how accurately the model can predict traffic on days it has not seen before. I am not interpreting the model's coefficients, including the congestion pricing variables, as causal effects.

## 2. Stakeholder

The Metropolitan Transportation Authority (MTA) could use these predictions to plan staffing and manage traffic at each crossing. For example, if the model predicts higher traffic on a certain day, the MTA could schedule more toll and traffic staff. If it predicts lower traffic, it could plan accordingly.

## 3. Data

**Dataset:** MTA Bridges and Tunnels Hourly Crossings: Beginning 2019, from New York State Open Data.

**Source:** https://data.ny.gov/Transportation/MTA-Bridges-and-Tunnels-Hourly-Crossings-Beginning/ebfx-2m7v/about_data

I downloaded the dataset on November 23, 2026.

I narrowed the data down to:
- 2-axle passenger cars traveling toward Manhattan.
- Three crossings: Queens Midtown Tunnel and Hugh L. Carey Tunnel (both enter the Congestion Relief Zone), and Henry Hudson Bridge (enters Manhattan outside the zone).
- January 5, 2024 to January 4, 2026, covering one year before and one year after congestion pricing started on January 5, 2025.

I added the hourly traffic counts together to get daily totals. This gave me 2,193 observations, with 731 days for each crossing. I saved both the daily and hourly datasets in the data folder. I use the daily data for my models and the hourly data to check for missing observations.

About 2.85% of the expected hourly records are missing. Most of these missing records are from the Hugh L. Carey Tunnel, and 86% of them occur between midnight and 6 AM. This means that some daily traffic counts may be lower than the actual number of cars because not every hour was recorded. I kept all days in the dataset because I did not want to guess what the missing traffic counts would have been. I test whether this affects the model in Section 3.6.

## 4. Features

I use four features to predict daily traffic:
- **Facility:** Which crossing the cars are using.
- **Day of the week:** Whether it is Monday, Tuesday, etc.
- **Month:** The month of the year.
- **Post:** Whether congestion pricing was already in effect.

I chose these features because they are all known before the day being predicted. For example, the MTA knows which crossing is being evaluated, what day it is, and whether congestion pricing is in effect. The model does not use that day's actual traffic counts to make its prediction.

## 5. Models and Results

I compared two models: linear regression and random forest. I used an 80/20 train/test split and 5-fold cross-validation on the training data. I used RMSE to compare the models, where a lower number means the predictions are closer to actual traffic counts.

- **Linear regression:** CV RMSE of 3,367 and test RMSE of 3,529 (95% bootstrap CI: 3,011 to 4,091).
- **Random forest:** CV RMSE of 3,396 and test RMSE of 3,706 (95% bootstrap CI: 3,142 to 4,366).

The two models performed fairly similarly, and their confidence intervals overlap quite a bit. I chose linear regression because it is simpler and easier to explain, without giving up much predictive accuracy.

In practical terms, the linear model is off by about 3,500 cars on a typical day. That is roughly 9.5% of the average daily traffic of 37,075 cars.

**Compared with simple baselines**

I also compared my model against a few simpler ways of predicting traffic using the same test days.

| Baseline | Test RMSE | Model is better by |
|---|---:|---:|
| Overall average | 6,791 | 3,262 (95% CI: 2,817 to 3,760) |
| Average for each crossing | 4,567 | 1,038 (95% CI: 731 to 1,347) |
| Average for each crossing and weekday | 4,149 | 620 (95% CI: 409 to 823) |

The hardest baseline to beat was the average for each crossing and weekday. This makes sense because traffic already differs depending on which crossing people use and what day of the week it is. Even against this baseline, my model is about 15% more accurate. The confidence interval also does not include zero, suggesting that the improvement is meaningful.

**Prediction interval**

The dashboard gives a 90% prediction interval for each daily estimate. This means that instead of relying on one predicted number, the MTA can look at a range of possible traffic counts. The range extends 6,172 cars below and 4,511 cars above the prediction.

When I tested this range on days the model had not seen before, it included the actual traffic count 91.4% of the time. This is close to the 90% target, so the interval seems to capture the uncertainty reasonably well.

The range is wider below the prediction because the model sometimes overestimates traffic on days when there are unusually few cars, such as during snowstorms. Adding weather and holiday information could help improve predictions on these days.

## 6. Feature Importance

The most important feature is which crossing the cars use, followed by the day of the week and the month. This matches what I found when exploring the data earlier: traffic levels differ across crossings, and traffic also changes depending on the day and season.

However, feature importance only tells me which variables help the model make better predictions. It does not tell me whether congestion pricing caused traffic to change.

To measure the actual effect of congestion pricing, I would need a separate analysis with a comparison group that was not affected by the policy, such as a difference-in-differences model. However, Henry Hudson Bridge may not be a good comparison group because its traffic also increased after congestion pricing started.

The crossing, weekday, and month are the most useful features for predicting traffic, but they are not things the MTA can control. The congestion pricing variable is included in the model as an input, but this model is not designed to determine what toll the MTA should charge.

## 7. When the Model Would Fail

The model works best when traffic follows the same general patterns as the data it was trained on. If those patterns change, its predictions may become less accurate.

For example, a change in congestion pricing, a crossing closure, or more drivers switching routes could all affect traffic. The model also does not include weather or holidays, so it may predict too much traffic on days with snowstorms or unusual events.

I recommend that the MTA compare the model's predictions with actual traffic counts every month. If the prediction error rises well above 3,500 cars or the prediction interval covers fewer than about 80% of days, the MTA should consider retraining the model with newer data.

## 8. Robustness Checks

I ran several additional tests to see whether my results changed when I adjusted parts of the analysis. These checks are included in Section 3.6 of the notebook.

- **Adding Month:** Without Month, the model had a CV RMSE of 4,023. After adding Month, it decreased to 3,367. On the same test days, adding Month lowered RMSE by 589 cars (95% CI: 408 to 772). This suggests that accounting for seasonal traffic patterns improved the model.
- **Missing hours:** I also tested the model using only days with all 24 hours recorded. The test RMSE changed by only 25 cars (95% CI: -14 to 63). Since the confidence interval includes zero, there is no clear evidence that keeping days with missing hours hurts the model.
- **Time-based split:** My main model uses a random train/test split. To see how it performs when predicting actual future days, I also trained it on earlier dates and tested it on later dates. The RMSE increased to 3,789 cars (95% CI: 3,428 to 4,186), and the prediction interval covered 86.7% of days instead of the 90% target. This shows that predicting future traffic is a little harder than predicting randomly selected days.
- **Henry Hudson Bridge:** After congestion pricing started, traffic at Henry Hudson Bridge increased by about 715 cars per day (95% CI: 12 to 1,418). This analysis was added to answer a peer's question and is separate from the prediction model. It could suggest that some drivers switched to a crossing outside the congestion zone. It also shows how traffic patterns can change after a policy is introduced.

## 9. How to Run

1. Clone the repository:
   `git clone https://github.com/05haileywang/Final-Project.git`
2. Go into the project folder:
   `cd Final-Project`
3. Install the required packages:
   `pip install -r requirements.txt`
4. Open `final_project_starter.ipynb` and run all cells. The notebook loads the data directly from the repository, so it can also run in Google Colab without manually uploading the files.
5. To run the dashboard locally:
   `streamlit run app.py`

I used Python 3.13 and `random_state=42` to make the results reproducible. The last notebook cell prints the final results, including a linear regression test RMSE of 3,528.7.

## 10. Files

- `final_project_starter.ipynb`: Full analysis, including EDA, models, baselines, prediction intervals, robustness checks, and saving the model.
- `app.py`: Streamlit dashboard.
- `model.pkl`: Trained linear regression model.
- `app_numbers.json`: Column names, default values, and prediction interval used by the dashboard.
- `requirements.txt`: Required package versions.
- `data`: Daily and hourly datasets.
- `figures`: Figures created in the notebook.

## 11. Limitations

There are a few things to keep in mind when using this model:

- The model does not include weather or holidays, so it may overestimate traffic on storm days or holidays.
- The main train/test split is random rather than chronological. The time-based test shows that predicting future days is somewhat harder, so the main test results may be slightly optimistic.
- Most missing hourly observations come from the Hugh L. Carey Tunnel. If more hours go unrecorded, the daily traffic counts could be lower than the actual number of cars.
