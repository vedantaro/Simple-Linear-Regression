# Linear Regression

## Overview
I built this **Linear Regression Model** from scratch to better understand how everything works at the basic level.
The math involved is super important!

The model predicts a company's revenue by fitting a **best fit line** to past data. However, this approach may not be accurate because the revenue depends on many unpredictable factors.

## Table Of Contents
- [Linear Regression](#linear-regression)
  - [Overview](#overview)
  - [Table Of Contents](#table-of-contents)
  - [Installation](#installation)
  - [Documentation](#documentation)
    - [Web Scraping](#web-scraping)
    - [Linear Regression](#linear-regression-1)
      - [Loading Data](#loading-data)
      - [Simple Linear Regression (MATH)](#simple-linear-regression-math)
      - [Step 1: Calculate the Means](#step-1-calculate-the-means)
      - [Step 2: Calculate Deviations](#step-2-calculate-deviations)
      - [Step 3: Multiply Deviations](#step-3-multiply-deviations)
      - [Step 4: Square the X Deviations](#step-4-square-the-x-deviations)
      - [Step 5: Calculate the Slope (M)](#step-5-calculate-the-slope-m)
      - [Step 6: Calculate the Intercept (B)](#step-6-calculate-the-intercept-b)
      - [Final Equation](#final-equation)
  - [Output](#output)
  - [Reference](#reference)


## Installation
1. Install [Python](https://www.python.org/downloads/) on your machine.
2. Download the GitHub repository to your local system.
3. Set up a virtual environment:
    - Open your terminal and run the following commands:
        ```bash
        python -m venv .env
        .env/Scripts/Activate   # On Windows
        source .env/bin/activate  # On macOS/Linux
        pip install -r requirements.txt
        ```
    
## Documentation

### Web Scraping
This script collects (scrapes) revenue data from [companiesmarketcap](https://companiesmarketcap.com/)
and saves it into an Excel file.
   - To run it, open your terminal and type:
      ```bash
      python Scraping.py
      ```
      
In the code, there is a list of companies where you can add the names of the companies you want to scrape data.
- ```python
  Companies = ["nokia", "blackberry", "kodak", "yahoo", "ibm", "sony", "eastman kodak company"] 
  ```

After the scraping is finished, the code writes the data into an Excel file. Since the revenue values were in text format, I used an Excel formula to convert them into real numbers.

---

### Linear Regression
This code file predicts the next five years of revenue by fitting a **best-fit line** to the previous revenue data points.
  - To run it, open your terminal and type:
    ```bash
    python Main.py
    ```

#### Loading Data
1. After scraping the data and converting the revenue values in Excel, load the data using Pandas. 
2. Then filter it by selecting one company at a time.”

---

#### Simple Linear Regression (MATH)
Simple Linear Regression is a method used to find a straight line that best fits a set of data points.

* $\\X$ → Year
* $\\Y$ → Revenue

We want to fit this line: 
$$\text{Y} = {M} \times {X} + {B}$$

Where:
* $\\M$ = slope of the line
* $\\B$ = intercept (value of Y when X = 0)

---

#### Step 1: Calculate the Means
Computing the average of all years and all revenue values:
$$\text{Mean}_X = \frac{\sum X}{n}$$ 
$$\text{Mean}_Y = \frac{\sum Y}{n}$$

---

#### Step 2: Calculate Deviations
Measuring how far it is from the average for each data point:
$$\text{Deviation}_X = X - \text{Mean}_X$$
$$\text{Deviation}_Y = Y - \text{Mean}_Y$$

---

#### Step 3: Multiply Deviations
Multiplying both deviations:
$$\text{Product of Deviations} = \text{Deviation}_X \times \text{Deviation}_Y$$

Summing all of them:
$$\text{Sum of Product Deviations} = \sum \text{Product of Deviations}$$

---

#### Step 4: Square the X Deviations
$$\text{Deviation}_X^2 = (\text{Deviation}_X)^2$$

---

#### Step 5: Calculate the Slope (M)
The slope shows how much revenue changes per year:
$$\text{M} = \frac{\text{Sum of Product Deviations}}{\sum \text{Deviation}_X^2}$$

---

#### Step 6: Calculate the Intercept (B)
Once slope is known, i computed the intercept:
$$\text{B} = \text{Mean}_Y - (\text{M} \times \text{Mean}_X)$$

---

#### Final Equation
Now the best-fit line is:
$$\text{Predicted Revenue} = \text{M} \times \text{Year} + \text{B}$$

This line can be used to predict future revenue by plugging in future years.

---

## Output
![Model Diagram](./Source/Sony.png)
![Model Diagram](./Source/Yahoo.png)



## Reference
[Gate Smashers](https://youtu.be/zUQr6HAAKp4?si=AfK4A5sEQ9ekx53l)