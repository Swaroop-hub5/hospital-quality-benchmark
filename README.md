# 🏥 Global Hospital Quality Benchmark 2025 (Prototype)

![Project Status](https://img.shields.io/badge/Status-Prototype-green) ![Tech Stack](https://img.shields.io/badge/Tech-Python%20|%20Streamlit%20|%20Pandas-blue)

### **Overview**
This project is a **Data Science & Benchmarking simulation** designed to demonstrate the end-to-end creation of a healthcare quality ranking product. 

This tool ingests raw data, applies a rigorous normalization framework, and allows stakeholders to dynamically adjust weighting criteria to generate a **"Global Quality Index"** for hospitals across multiple regions.

### **📸 Dashboard Preview**
> *See the live dashboard interface below, featuring dynamic weighting sliders and real-time ranking updates.*

![Dashboard Screenshot](Screenshot.png)

### **✨ Key Features**
* **Dynamic Scoring Engine:** Users can adjust the weight of specific KPIs (e.g., prioritizing *Patient Satisfaction* over *Efficiency*) in real-time, instantly updating the global rankings.
* **Inverse-Metric Normalization:** The algorithm correctly handles conflicting metric directions:
    * *Higher is Better:* Patient Satisfaction (0-10 Scale).
    * *Lower is Better:* ER Wait Times & Readmission Rates.
* **Automated Benchmarking:** Instantly identifies top-performing facilities and regions based on the composite index.
* **Production-Ready Modular Code:** Organized into clear modules for data generation, ranking logic, and UI presentation.


### **🧠 The Methodology (The "Secret Sauce")**
The core value of this project is the **Ranking Engine**, which transforms disparate raw metrics into a comparable 0-100 score.

#### **1. Metric Normalization**
To compare "apples to oranges" (e.g., *Minutes* vs. *Percentages*), we use Min-Max Normalization:

* **Standard Normalization (Higher = Better):**
    $$Score = \frac{x - \min(x)}{\max(x) - \min(x)} \times 100$$
    *Applied to: Patient Satisfaction Scores*

* **Inverse Normalization (Lower = Better):**
    $$Score = \frac{\max(x) - x}{\max(x) - \min(x)} \times 100$$
    *Applied to: ER Wait Times, Readmission Rates*

#### **2. Weighted Composite Index**
The final **Global Quality Index** is calculated as a weighted average:

$$Index = (S_{sat} \times W_{sat}) + (S_{wait} \times W_{wait}) + (S_{readmit} \times W_{readmit})$$
