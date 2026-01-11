import pandas as pd
import numpy as np

def generate_hospital_data(n_hospitals: int = 50) -> pd.DataFrame:
    """
    Generates a mock dataset of hospitals with varying performance metrics.
    
    Args:
        n_hospitals (int): Number of facilities to simulate.
        
    Returns:
        pd.DataFrame: Raw dataset with wait times, satisfaction, and readmission rates.
    """
    np.random.seed(42)  # For reproducibility during demo
    
    data = {
        'Hospital_ID': [f"HOSP-{i:03d}" for i in range(1, n_hospitals + 1)],
        'Region': np.random.choice(['North America', 'EMEA', 'APAC', 'LATAM'], n_hospitals),
        # Metric A: ER Wait Time (Lower is Better)
        'Avg_ER_Wait_Mins': np.round(np.random.normal(45, 15, n_hospitals), 1),
        # Metric B: Patient Satisfaction (Higher is Better)
        'Patient_Sat_Score': np.round(np.clip(np.random.normal(7.5, 1.2, n_hospitals), 1, 10), 1),
        # Metric C: Readmission Rate (Lower is Better)
        'Readmission_Rate_Pct': np.round(np.clip(np.random.normal(12, 4, n_hospitals), 0, 100), 1)
    }
    
    df = pd.DataFrame(data)
    
    # Introduce some realistic "noise" (outliers)
    df.loc[0, 'Avg_ER_Wait_Mins'] = 120  # A struggling hospital
    df.loc[1, 'Patient_Sat_Score'] = 9.9 # A top-tier center
    
    return df