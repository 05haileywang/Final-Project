import json
import joblib
import numpy as np
import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt

st.set_page_config(page_title="Manhattan Traffic Prediction", layout="wide")
st.title("Manhattan Traffic Prediction")
st.markdown("Predict daily passenger vehicle entries to help the MTA allocate resources across facilities.")

@st.cache_resource
def load():
    return joblib.load("model.pkl"), json.load(open("app_numbers.json"))

model, nums = load()

# Inputs
st.sidebar.header("Scenario")

facilities = [
    "Henry Hudson Bridge",
    "Hugh L. Carey Tunnel",
    "Queens Midtown Tunnel"
]

days = [
    "Monday", "Tuesday", "Wednesday", "Thursday",
    "Friday", "Saturday", "Sunday"
]

facility = st.sidebar.selectbox("Facility", facilities)
day = st.sidebar.selectbox("Day of the Week", days)
period = st.sidebar.selectbox(
    "Congestion Pricing",
    ["Before", "After"]
)

# Create model inputs
def make_row(facility, day, period):
    row = nums["defaults"].copy()

    for col in nums["columns"]:
        if col.startswith(("Facility_", "Day_of_Week_")):
            row[col] = 0

    if "Facility_" + facility in row:
        row["Facility_" + facility] = 1

    if "Day_of_Week_" + day in row:
        row["Day_of_Week_" + day] = 1

    row["Post"] = int(period == "After")
    row["Inside_Post"] = int(facility != "Henry Hudson Bridge") * row["Post"]

    return row

row = make_row(facility, day, period)
X = pd.DataFrame([row])[nums["columns"]]

# Prediction and interval
pred = model.predict(X)[0]
lo, hi = pred + nums["err_lo"], pred + nums["err_hi"]

c1, c2 = st.columns(2)

c1.metric("Predicted Daily Vehicle Entries", f"{pred:,.0f}")
c2.metric(f"{nums['level']:.0%} Prediction Interval",
          f"{lo:,.0f} to {hi:,.0f}")

st.caption(
    f"The interval is the middle 90% of the errors the model made "
    f"on held-out data. On other held-out rows, it covered "
    f"{nums['measured_coverage']:.1%}. It shows typical prediction "
    "error, not uncertainty in the model itself."
)

# Interactive chart
grid = np.arange(len(days))

Xg = pd.DataFrame([
    make_row(facility, d, period) for d in days
])[nums["columns"]]

pg = model.predict(Xg)

fig, ax = plt.subplots(figsize=(9, 4))

ax.fill_between(
    grid, pg + nums["err_lo"], pg + nums["err_hi"],
    alpha=0.2, label="90% Prediction Interval"
)

ax.plot(grid, pg, marker="o", label="Predicted Traffic")

ax.axvline(days.index(day), ls="--", color="red",
           label="Selected Day")

ax.set_xticks(grid)
ax.set_xticklabels(days, rotation=30)
ax.set_xlabel("Day of the Week")
ax.set_ylabel("Predicted Daily Vehicle Entries")
ax.set_title("Predicted Traffic by Day of the Week")
ax.yaxis.set_major_formatter(
    plt.FuncFormatter(lambda x, p: f"{x:,.0f}")
)

ax.legend()
plt.tight_layout()
st.pyplot(fig)
