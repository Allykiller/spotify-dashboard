# Spotify User Analytics Dashboard

## Overview

This project analyzes user behavior data from a Spotify-like platform to generate insights about engagement, subscription patterns, and user distribution across regions and plans.

The dashboard provides a comprehensive view of user activity, supporting data-driven decisions for growth, retention, and monetization strategies.

---

## Objective

The main objective of this project is to:

* Analyze user behavior and engagement patterns
* Understand subscription distribution (Free vs Premium plans)
* Identify geographic trends in user base
* Monitor growth and activity over time
* Provide actionable insights for product and marketing teams

---

## Tools and Technologies

* Python (Pandas)
* Data visualization libraries
* Dashboard development
* CSV dataset (50,000 records)

---

## Dataset Description

The dataset contains user-level information, including:

* Country
* Subscription plan (Free, Premium, Family, etc.)
* User status (Active / Inactive)
* Age group
* Engagement metrics
* Weekly listening hours
* Satisfaction rating

---

## Dashboard Features

### Key Metrics

* Total users
* Active users
* Premium subscribers
* Average rating
* Average hours per week

### Analysis Modules

* Subscription plan distribution
* Top countries by number of users
* User growth over time
* Engagement and retention analysis

### Filters

* Country
* Subscription plan
* User status
* Age group

---

## Key Insights

* A significant portion of users are on the Free plan, indicating opportunities for premium conversion
* Premium users represent a strong segment, suggesting successful monetization strategies
* User distribution is concentrated in a few key countries, highlighting priority markets
* Engagement levels (hours per week) suggest consistent platform usage
* Active users represent a high percentage of the base, indicating good retention performance

---

## How to Run

```bash
pip install -r requirements.txt
python "DASH SPOTIFY.py"
```

---

## Project Structure

```
project/
├── DASH SPOTIFY.py
├── spotify_user_behavior_realistic_50000_rows.csv
├── requirements.txt
└── README.md
```

---

## Future Improvements

* Deploy the dashboard as a web application (Streamlit)
* Integrate real-time or API-based data sources
* Add cohort analysis for retention tracking
* Implement user segmentation models
* Improve data pipeline automation

---

## Business Impact

This project demonstrates how user data can be leveraged to:

* Improve conversion from Free to Premium plans
* Identify high-value user segments
* Optimize marketing strategies by region
* Enhance user retention through behavioral insights

It reflects a practical application of data analysis in digital product environments.
