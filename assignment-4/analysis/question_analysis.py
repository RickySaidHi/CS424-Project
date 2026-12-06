"""
Analysis for Task 2 of the Assignment 4 README. Each section starts with
one of our questions, runs the checks we used to investigate it, and ends
with a comment describing what the output showed.
"""
# Run this from inside the assignment-4/analysis folder

import pandas as pd

# get data into pandas
DATA = "../../processed_data/observations_clean.csv"

TIME_ORDER = ["Morning", "Midday", "Afternoon"]

data = pd.read_csv(DATA)
data["rain_group"] = data["weather"].apply(
    lambda weather: "Rain" if weather == "Rain" else "No rain"
)
data["weekday"] = pd.to_datetime(data["date"]).dt.day_name()


def section(title):
    print("\n")
    print(title)


# Question 1. Is the midday peak consistent across lounges and weeks, or are a few busy visits pulling the averages up?
section("Question 1. Is the midday peak consistent?")

overall = (
    data.groupby("time_of_day")[
        ["chair_occupancy_pct", "table_occupancy_pct", "has_open_table"]
    ]
    .mean()
    .reindex(TIME_ORDER)
    .round(2)
)
overall["visits"] = data.groupby("time_of_day").size()
print(overall)
overall.to_csv("q1_overall_by_time.csv")

# group into different weeks
by_week = (
    data[data["semester_week"].isin([6, 7])]
    .groupby(["location_label", "semester_week", "time_of_day"])[
        "chair_occupancy_pct"
    ]
    .mean()
    .unstack()[TIME_ORDER]
    .round(1)
)
by_week["busiest_period"] = by_week[TIME_ORDER].idxmax(axis=1)
print(by_week)
print("Location-week pairs where midday was busiest:",
      (by_week["busiest_period"] == "Midday").sum(), "of", len(by_week))
by_week.to_csv("q1_location_week_by_time.csv")

# Same lounge on the same day, midday minus morning
same_day = (
    data.groupby(["date", "location_label", "time_of_day"])[
        "chair_occupancy_pct"
    ]
    .mean()
    .unstack()
    .dropna(subset=["Morning", "Midday"])
)
same_day["midday_minus_morning"] = same_day["Midday"] - same_day["Morning"]
print("Same-day pairs:", len(same_day),
      "| midday higher:", (same_day["midday_minus_morning"] > 0).sum(),
      "| median gap:", round(same_day["midday_minus_morning"].median(), 1))
print("Smallest gaps:")
print(same_day.nsmallest(8, "midday_minus_morning").round(1))
same_day.round(2).to_csv("q1_same_day_pairs.csv")

open_table = (
    data.groupby(["location_label", "time_of_day"])["has_open_table"]
    .mean()
    .unstack()[TIME_ORDER]
    .round(2)
)
print(open_table)
open_table.to_csv("q1_open_table_rate.csv")

# What we found
# Midday had the highest chair occupancy at all 7 lounges in both week 6 and
# week 7 (14 of 14). In all 43 same-day pairs, midday was higher than morning,
# with a median increase of about 31 points. Six of the eight smallest increases
# came from Friday 10/2, where midday was only 2 to 4 points above morning.
# Empty tables also got harder to find at midday, for example
# Commuter Center went from 100% of morning visits to 29% of midday visits.

# Question 2. Does rain lower occupancy in outdoor spaces, indoor spaces, or both?
section("Question 2. Does rain lower occupancy?")

print("Rain dates:", sorted(data.loc[data["rain_group"] == "Rain", "date"].unique()))

unmatched = (
    data.groupby(["space_type", "rain_group"])["chair_occupancy_pct"]
    .agg(["mean", "count"])
    .round(1)
)
print("Dashboard weather filter only (not matched):")
print(unmatched)
unmatched.to_csv("q2_unmatched.csv")

mix = data.groupby(["rain_group", "time_of_day"]).size().unstack()[TIME_ORDER]
print("Time-of-day mix of rain vs no-rain visits:")
print(mix)

# Rain fell on Wed 9/30 and Thu 10/1 (week 6). The closest sunny match is the
# same weekday one week later, Wed 10/7 and Thu 10/8 (week 7).
matched_dates = ["9/30/2026", "10/1/2026", "10/7/2026", "10/8/2026"]
matched = data[data["date"].isin(matched_dates)]

matched_space = (
    matched.groupby(["weekday", "time_of_day", "space_type", "rain_group"])[
        "chair_occupancy_pct"
    ]
    .mean()
    .unstack()
    .round(1)
)
matched_space["rain_minus_no_rain"] = (
    matched_space["Rain"] - matched_space["No rain"]
).round(1)
print(matched_space)
matched_space.to_csv("q2_matched_space_type.csv")

matched_location = (
    matched.groupby(["weekday", "time_of_day", "location_label", "rain_group"])[
        "chair_occupancy_pct"
    ]
    .mean()
    .unstack()
    .round(1)
)
matched_location["rain_minus_no_rain"] = (
    matched_location["Rain"] - matched_location["No rain"]
).round(1)
matched_location.to_csv("q2_matched_location.csv")

west = data[data["location_label"] == "West Terrace"][
    ["date", "weekday", "time_of_day", "weather", "chair_occupancy_pct"]
].sort_values("chair_occupancy_pct")
print("West Terrace visits (low and high ends):")
print(pd.concat([west.head(3), west.tail(3)]))

# What we found
# All rainy visits came from just two days (9/30 and 10/1), and the no rain
# group is mostly mornings, so comparing the weather filters directly mixes
# weather with time of day. In the matched comparisons, outdoor occupancy was
# higher on the rainy day in 3 of 4 cases, and only Wednesday afternoon showed
# a clear drop. The West Terrace 62% vs 1.56% gap from Assignment 1 compared a
# sunny midday with a rainy afternoon. At the same weekday and time, the gap
# was closer to 12 points. Rain had no consistent effect in our data.

# Question 3. Does chair occupancy show how hard it is to find a table, or do tables run out first at some lounges?
section("Question 3. Do tables run out before chairs?")

location = data.groupby("location_label").agg(
    total_chairs=("total_chairs", "first"),
    total_tables=("total_tables", "first"),
    visits=("visit_id", "size"),
    chair_pct=("chair_occupancy_pct", "mean"),
    table_pct=("table_occupancy_pct", "mean"),
    gap=("table_chair_gap", "mean"),
    open_table_rate=("has_open_table", "mean"),
    seats_per_taken_table=("people_per_table", "mean"),
)
location["chairs_per_table"] = location["total_chairs"] / location["total_tables"]
location["visits_all_tables_taken"] = (
    data[data["has_open_table"] == 0].groupby("location_label").size()
)
location["visits_all_tables_taken"] = (
    location["visits_all_tables_taken"].fillna(0).astype(int)
)
location["chair_table_corr"] = data.groupby("location_label")[
    ["chair_occupancy_pct", "table_occupancy_pct"]
].apply(
    lambda rows: rows["chair_occupancy_pct"].corr(rows["table_occupancy_pct"])
)
location = location.sort_values("gap").round(2)
print(location.to_string())
location.to_csv("q3_location_summary.csv")

montgomery = data[data["location_label"] == "Montgomery Lounge"]
full = montgomery[montgomery["has_open_table"] == 0]
print("Montgomery visits with every table taken:", len(full), "of", len(montgomery))
print("  of those, under 35% of chairs taken:",
      (full["chair_occupancy_pct"] < 35).sum())
print(
    montgomery[
        ["date", "time_of_day", "occupied_chairs", "occupied_tables",
         "chair_occupancy_pct", "table_occupancy_pct", "people_per_table"]
    ]
    .sort_values("chair_occupancy_pct")
    .head(8)
    .to_string()
)

# What we found
# Montgomery Lounge had every table taken in 15 of 24 visits even though only
# 34% of its chairs were taken on average. In 8 of those 15 visits, fewer than
# 35% of chairs were taken. Montgomery has the most chairs per table (7.2) and
# an empty table on only 38% of visits. At most lounges chair and table
# occupancy rise together (correlation 0.82 to 0.96), but at Montgomery and
# Pier Room it is only about 0.5, so chair occupancy says much less about
# whether a table is open there.

# What our data couldn't resolve. Does study space use drop later in the semester?
# We asked this because of gaps in the first three questions. In Question 1,
# the midday peak could only be checked in weeks 6 and 7, since those are the
# only weeks with midday and afternoon visits. In Question 2, every matched
# comparison put a rainy day from week 6 against a sunny day from week 7, so
# anything that changed between weeks was mixed in. In Question 3, all four of
# Montgomery Lounge's visits from weeks 8 and 9 were among its eight least
# crowded. All three pointed to the time of the semester as something we
# hadn't accounted for.
section("What our data couldn't resolve. Does use drop later in the semester?")

morning = data[data["time_of_day"] == "Morning"].copy()
morning["period"] = morning["semester_week"].apply(
    lambda week: "Weeks 8-9" if week >= 8 else "Weeks 6-7"
)
morning["hour"] = morning["time"].str.split(":").str[0].astype(int)

summary = morning.groupby("period").agg(
    chair_pct=("chair_occupancy_pct", "mean"),
    mean_temp=("temperature", "mean"),
    visits=("visit_id", "size"),
).round(1)
print(summary)
summary.to_csv("unresolved_morning_by_period.csv")

eight_am = (
    morning[morning["hour"] == 8]
    .groupby("period")["chair_occupancy_pct"]
    .agg(["mean", "count"])
    .round(1)
)
print("8 AM hour visits only:")
print(eight_am)

per_location = (
    morning.groupby(["location_label", "period"])["chair_occupancy_pct"]
    .mean()
    .unstack()
    .round(1)
)
print(per_location)
per_location.to_csv("unresolved_morning_by_location.csv")

print("Visits per week by time of day:")
print(data.groupby(["semester_week", "time_of_day"]).size().unstack()[TIME_ORDER])
print("Morning temperature vs chair occupancy correlation:",
      round(morning["temperature"].corr(morning["chair_occupancy_pct"]), 2))

# What we found
# Morning chair occupancy dropped from 22.0% in weeks 6 and 7 to 15.0% in
# weeks 8 and 9, and it was lower at all 7 lounges. Looking only at visits in
# the 8 AM hour gives almost the same drop, and temperature barely changed
# (60.2 vs 59.1 degrees, correlation of -0.03). We couldn't explain it because
# weeks 8 and 9 only have morning visits, week 8 only has 8 visits, and we
# didn't record exams, events, or room reservations.