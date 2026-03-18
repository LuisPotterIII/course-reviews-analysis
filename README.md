# Course Reviews Data Analysis

## Project Overview

This project analyzes course reviews using **Python and Pandas**.
The dataset contains ratings and comments from students over time.

The goal of this analysis is to explore:

* Rating distributions
* Average ratings per course
* Rating trends over time
* Review activity
* Differences in ratings by weekday

The project demonstrates **data analysis, aggregation, and visualization skills** using the Python data stack.

---

# Dataset

The dataset used in this project is:

```
data/reviews.csv
```

Main columns:

* **Course Name** – Name of the course
* **Rating** – Rating given by the user
* **Comment** – Optional user comment
* **Timestamp** – Date of the review

---

# Technologies Used

* Python
* Pandas
* Matplotlib
* Jupyter Notebook

---

# Project Structure

```
course-reviews-analysis/
│
├── data/
│   └── reviews.csv
│
├── notebooks/
│   └── analysis.ipynb
│
├── src/
│   └── analysis.py
│
├── images/
│   └── charts/
│       ├── rating_distribution.png
│       ├── average_rating_per_course.png
│       ├── rating_over_time.png
│       ├── review_count_per_course.png
│       └── rating_by_weekday.png
│
├── requirements.txt
└── README.md
```

---

# Analysis

## Rating Distribution

This chart shows how ratings are distributed across all course reviews.

![Rating Distribution](images/charts/rating_distribution.png)

Most ratings are concentrated at **5 stars**, with a significant number of ratings between **4 and 4.5**. This distribution suggests a generally high level of user satisfaction across the courses.

---

## Average Rating per Course

This chart compares the average rating for each course.

![Average Rating per Course](images/charts/average_rating_per_course.png)

All courses have an average rating above **4 stars**, indicating consistently positive feedback. The averages appear relatively close to each other, suggesting a similar perceived quality across the courses.

---

## Rating Trend Over Time

This chart illustrates how course ratings have evolved over time.

![Rating Trend](images/charts/rating_over_time.png)

Overall, the trend shows a **slight but steady increase in average ratings**.

Key observations:

- There is a **noticeable dip in ratings between late 2018 and early 2019**.
- By **2021**, the average ratings appear higher than in previous years.

---

## Review Count per Course

This chart shows the total number of reviews for each course.

![Review Count](images/charts/review_count_per_course.png)

One course, **"The Python Mega Course: Build 10 Real World Applications"**, clearly stands out with **nearly 35,000 reviews**, significantly higher than the second most reviewed course, which has around **7,000 reviews**. This suggests that the course has a much larger user base or higher popularity.

---

## Average Rating by Weekday

This chart shows how average ratings vary depending on the day of the week.

![Rating by Weekday](images/charts/rating_by_weekday.png)

Two patterns stand out:

- Ratings tend to be **slightly higher on Fridays**.
- Ratings appear to be **slightly lower on Wednesdays**.

However, the differences are relatively small, suggesting that the day of the week does not have a strong impact on rating behavior.

---

## Key Insights

- Ratings are heavily concentrated at 4–5 stars, indicating strong user satisfaction.
- Course ratings are consistently above 4 stars across all courses.
- Ratings show a slight upward trend over time.
- One course ("The Python Mega Course: Build 10 Real World Applications") dominates the number of reviews.
- Minor variations in ratings exist across weekdays, but the differences are relatively small.

---

# How to Run the Project

### 1 Install dependencies

```
pip install -r requirements.txt
```

### 2 Run the analysis script

```
python src/analysis.py
```

### 3 Open the notebook

```
notebooks/analysis.ipynb
```

---

# Author

Luis Fernando

Python • Data Analysis • Data Visualization
