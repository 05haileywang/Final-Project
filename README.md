# ECON 3916 Final Project: Predicting Daily Car Traffic into Manhattan

Hailey Wang

Dashboard: https://econ3916midtermproject-esedyvbjyvrn9s5jlchvwt.streamlit.app/

Video: https://youtu.be/pxIrFoHdmaI

Notebook: `final_project_starter.ipynb`

Note: The video shows an earlier version of my model, which had a test RMSE of 4,118. After recording the video, I added Month as a feature, which improved the test RMSE to 3,529. The numbers in this README, notebook, and report reflect the final version.

## Summary

This project looks at whether I can predict how many cars enter Manhattan through three crossings each day. The MTA could use these predictions to help plan daily staffing and manage traffic.

My final model is usually off by about 3,500 cars on a typical day (test RMSE 3,529, 95% CI: 3,011 to 4,091). This is about 620 cars more accurate than a simple prediction based on the average for each crossing and weekday (95% CI: 409 to 823).

The dashboard also shows a range of possible traffic counts instead of just one prediction. On a typical day, actual traffic falls between 6,172 cars below and 4,511 cars above the predicted number.

The model works best when traffic follows its usual patterns. However, it may become less accurate when something changes, such as a toll increase, a road closure, or drivers switching routes.

## 1. Prediction Question

Can I predict how many 2-axle passenger cars will enter Manhattan each day based on the crossing, day of the week, month, and whether congestion pricing is in effect?

This is a prediction question, not a question about whether congestion pricing caused traffic to decrease. I want to see how well the model predicts traffic on days it has not seen before. I am not treating the model's coefficients, including the congestion pricing variables, as evidence of a causal effect.

## 2. Stakeholder

The Metropolitan Transportation Authority (MTA) could use these predictions to help plan staffing and manage traffic at each crossing. For example, if the model predicts more traffic on a certain day, the MTA could schedule more toll and traffic staff. If it predicts less traffic, it could adjust its staffing plans.

## 3. Data

I used the MTA Bridges and Tunnels Hourly Crossings: Beginning 2019 dataset from New York State Open Data.

Source: https://data.ny.gov/Transportation/MTA-Bridges-and-Tunnels-Hourly-Crossings-Beginning/ebfx-2m7v/about_data

I downloaded the dataset on November 23, 2026.

I narrowed the data down to:
- 2-axle passenger cars traveling toward Manhattan.
- Three crossings: Queens Midtown Tunnel and Hugh L. Carey Tunnel, which both enter the Congestion Relief Zone, and Henry Hudson Bridge, which enters Manhattan outside the zone.
- January 5, 2024 to January 4, 2026, covering one year before and one year after congestion pricing started on January 5, 2025.

I added the hourly traffic counts together to get daily totals. This gave me 2,193 observations, with 731 days for each crossing. I saved both the daily and hourly datasets in the data folder. I use the daily data for my models and the hourly data to check for missing observations.

About 2.85% of the expected hourly records are missing. Most of these missing records come from the Hugh L. Carey Tunnel, and 86% occur between midnight and 6 AM. This means some daily traffic counts may be lower than the actual number of cars because not every hour was recorded. I kept these days in the dataset rather than guessing what the missing traffic counts would have been. I also tested whether this affected the results in Section 8.

## 4. Features

I used five features to predict daily traffic:

- Facility: Which crossing the cars are using.
- Day of the week: Whether it is Monday, Tuesday, etc.
- Month: The month of the year.
- Post: Whether congestion pricing was already in effect.
- Inside_Post: Whether the crossing leads into the Congestion Relief Zone and congestion pricing was in effect.

I chose these features because they are all known before the day being predicted. For example, the MTA already knows which crossing is being evaluated, what day it is, and whether congestion pricing is in effect. The model does not use that day's actual traffic count to make its prediction.

## 5. Models and Results

I compared two models: linear regression and random forest. I used an 80/20 train/test split and 5-fold cross-validation on the training data. I used RMSE to compare the models. A lower RMSE means the predictions are closer to the actual traffic counts.

- Linear regression: CV RMSE of 3,367 and test RMSE of 3,529 (95% bootstrap CI: 3,011 to 4,091).
- Random forest: CV RMSE of 3,396 and test RMSE of 3,706 (95% bootstrap CI: 3,142 to 4,366).

Both models performed pretty similarly, and their confidence intervals overlap quite a bit. I chose linear regression because it is simpler and easier to explain without giving up much predictive accuracy.

In practical terms, the linear regression model is off by about 3,500 cars on a typical day. This is about 9.5% of the average daily traffic of 37,075 cars.

I also compared my model with a few simpler ways of predicting traffic using the same test days:

| Baseline | Test RMSE | How much better my model performed |
|---|---:|---:|
| Overall average | 6,791 | 3,262 (95% CI: 2,817 to 3,760) |
| Average for each crossing | 4,567 | 1,038 (95% CI: 731 to 1,347) |
| Average for each crossing and weekday | 4,149 | 620 (95% CI: 409 to 823) |

The hardest baseline to beat was the average for each crossing and weekday. This makes sense because traffic already differs depending on the crossing and the day of the week. Even compared with this baseline, my model is about 15% more accurate. The confidence interval also does not include zero, which suggests that the improvement is meaningful.

The dashboard also gives a 90% prediction interval for each daily estimate. Instead of relying on one predicted number, the MTA can look at a range of possible traffic counts. The range extends 6,172 cars below and 4,511 cars above the prediction.

When I tested this range on days the model had not seen before, it included the actual traffic count 91.4% of the time. This is close to the 90% target, so the range does a reasonable job of showing the uncertainty in each prediction.

The range is wider below the prediction because the model sometimes overestimates traffic on days when there are unusually few cars, such as during snowstorms. Adding weather and holiday information could help improve predictions on these days.

## 6. Feature Importance

The most useful feature for predicting traffic is which crossing the cars use, followed by the day of the week and the month. This matches what I found when exploring the data: traffic levels differ across crossings and also change depending on the day and season.

However, feature importance only shows which variables help the model make better predictions. It does not tell me whether congestion pricing caused traffic to change.

To measure the actual effect of congestion pricing, I would need a separate analysis with a comparison group that was not affected by the policy, such as a difference-in-differences model. However, Henry Hudson Bridge may not be a good comparison group because its traffic was also higher after congestion pricing started.

The crossing, weekday, and month are the most useful features for predicting traffic, but they are not things the MTA can control. Congestion pricing is included as an input, but this model is not designed to determine what toll the MTA should charge.

## 7. When the Model Would Fail

The model works best when traffic follows the same general patterns as the data it was trained on. If those patterns change, its predictions may become less accurate.

For example, a change in congestion pricing, a crossing closure, or more drivers switching routes could affect traffic. The model also does not include weather or holidays, so it may predict too much traffic on days with snowstorms or unusual events.

I recommend that the MTA compare the model's predictions with actual traffic counts every month. If the prediction error rises above about 4,100 cars (the top of the 95% interval), or if the prediction interval covers fewer than about 80% of days, the MTA should consider retraining the model with newer data.

## 8. Robustness Checks

I ran a few additional tests to see whether the results changed when I adjusted parts of the analysis. These checks are included in Section 3.6 of the notebook.

- Adding Month: Without Month, the model had a CV RMSE of 4,023. After adding Month, it decreased to 3,367. Using the same test days, adding Month lowered RMSE by 589 cars (95% CI: 408 to 772). This suggests that including seasonal patterns helped the model make better predictions.
- Missing hours: I tested the model again using only days with all 24 hours recorded. The test RMSE changed by only 25 cars (95% CI: -14 to 63). Since the confidence interval includes zero, there is no clear evidence that keeping days with missing hours hurts the model.
- Time-based split: My main model uses a random train/test split. To see how well it would predict actual future days, I also trained it on earlier dates and tested it on later ones. The RMSE increased to 3,789 cars (95% CI: 3,428 to 4,186), and the prediction interval covered 86.7% of days instead of the 90% target. This shows that predicting future traffic is a little harder than predicting randomly selected days.
- Henry Hudson Bridge: Daily traffic was about 715 cars higher after congestion pricing began, compared with the same weekday and month before (95% CI: 12 to 1,418, p = 0.046). This could be because drivers were avoiding the toll or because of normal traffic growth. This test cannot tell the difference. I included it to address a peer's question, and it is separate from the prediction model.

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

I used Python 3.13 and `random_state=42` so the results can be reproduced. The last notebook cell prints the final results, including a linear regression test RMSE of 3,528.7.

## 10. Files

- `final_project_starter.ipynb`: Full analysis, including data exploration, models, baselines, prediction intervals, robustness checks, and saving the model.
- `app.py`: Streamlit dashboard.
- `model.pkl`: Trained linear regression model.
- `app_numbers.json`: Column names, default values, and prediction interval used by the dashboard.
- `requirements.txt`: Required package versions.
- `data`: Daily and hourly datasets.
- `figures`: Figures created in the notebook.

## 11. Limitations

There are a few things to keep in mind when using this model:

- The model does not include weather or holidays, so it may overestimate traffic on storm days or holidays.
- The main train/test split is random rather than chronological. The time-based test shows that predicting future days is a little harder, so the main test results may be slightly optimistic.
- Most missing hourly observations come from the Hugh L. Carey Tunnel. If more hours go unrecorded, the daily traffic counts could be lower than the actual number of cars.
