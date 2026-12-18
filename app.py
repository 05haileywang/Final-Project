import json
import joblib
import numpy as np
import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt

st.set_page_config(page_title="Manhattan Traffic Prediction", layout="wide")
st.title("Manhattan Traffic Prediction")
st.markdown("Predict daily passenger car entries into Manhattan at three MTA crossings, "
            "to help the MTA plan staffing and traffic management.")

@st.cache_resource
def load():
    return joblib.load("model.pkl"), json.load(open("app_numbers.json"))

model, nums = load()

# Inputs
st.sidebar.header("Scenario")
facilities = ["Henry Hudson Bridge", "Hugh L. Carey Tunnel", "Queens Midtown Tunnel"]
days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
months = ["January", "February", "March", "April", "May", "June", "July",
          "August", "September", "October", "November", "December"]

facility = st.sidebar.selectbox("Facility", facilities)
day = st.sidebar.selectbox("Day of the Week", days)
month = st.sidebar.selectbox("Month", months)
period = st.sidebar.selectbox("Congestion Pricing",
                              ["After (Jan 5, 2025 on)", "Before (before Jan 5, 2025)"])

def make_row(facility, day, month, period):
    row = nums["defaults"].copy()
    for col in nums["columns"]:
        if col.startswith(("Facility_", "Day_of_Week_", "Month_")):
            row[col] = 0
    for prefix, value in [("Facility_", facility), ("Day_of_Week_", day), ("Month_", month)]:
        if prefix + value in row:
            row[prefix + value] = 1
    row["Post"] = int(period.startswith("After"))
    row["Inside_Post"] = int(facility != "Henry Hudson Bridge") * row["Post"]
    return row

row = make_row(facility, day, month, period)
X = pd.DataFrame([row])[nums["columns"]]

# Prediction and interval
pred = model.predict(X)[0]
lo, hi = pred + nums["err_lo"], pred + nums["err_hi"]

c1, c2 = st.columns(2)
c1.metric("Predicted Daily Car Entries", f"{pred:,.0f}")
c2.metric(f"{nums['level']:.0%} Prediction Interval", f"{lo:,.0f} to {hi:,.0f}")

st.caption(
    f"The interval is the middle 90% of the errors the model made on held-out days. "
    f"On other held-out days it covered {nums['measured_coverage']:.1%}. "
    "It shows typical prediction error, not uncertainty in the model itself. "
    "The model cannot see weather or special events, so storm days can fall below the range."
)

# Chart that moves with the inputs
grid = np.arange(len(days))
Xg = pd.DataFrame([make_row(facility, d, month, period) for d in days])[nums["columns"]]
pg = model.predict(Xg)

fig, ax = plt.subplots(figsize=(9, 4))
ax.fill_between(grid, pg + nums["err_lo"], pg + nums["err_hi"], alpha=0.2, label="90% Prediction Interval")
ax.plot(grid, pg, marker="o", label="Predicted Traffic")
ax.axvline(days.index(day), ls="--", color="red", label="Selected Day")
ax.set_xticks(grid)
ax.set_xticklabels(days, rotation=30)
ax.set_xlabel("Day of the Week")
ax.set_ylabel("Predicted Daily Car Entries")
ax.set_title(f"Predicted Traffic by Day: {facility}, {month}")
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f"{x:,.0f}"))
ax.legend()
plt.tight_layout()
st.pyplot(fig)
