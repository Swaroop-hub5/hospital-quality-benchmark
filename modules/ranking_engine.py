import pandas as pd

class StatistaRanker:
    """
    Engine to normalize disparate metrics and calculate a weighted composite score.
    """
    
    def __init__(self, df: pd.DataFrame):
        self.df = df.copy()

    def _normalize(self, series: pd.Series, lower_is_better: bool = False) -> pd.Series:
        """Min-Max Normalization to scale values between 0 and 100."""
        min_val = series.min()
        max_val = series.max()
        
        if lower_is_better:
            # Invert: Lowest value gets 100, Highest gets 0
            return ((max_val - series) / (max_val - min_val)) * 100
        else:
            # Standard: Highest value gets 100
            return ((series - min_val) / (max_val - min_val)) * 100

    def calculate_rankings(self, w_wait: float, w_sat: float, w_readmit: float) -> pd.DataFrame:
        """
        Applies weights to normalized scores to generate the final Index.
        """
        # 1. Normalize Metrics
        self.df['Score_Wait'] = self._normalize(self.df['Avg_ER_Wait_Mins'], lower_is_better=True)
        self.df['Score_Sat'] = self._normalize(self.df['Patient_Sat_Score'], lower_is_better=False)
        self.df['Score_Readmit'] = self._normalize(self.df['Readmission_Rate_Pct'], lower_is_better=True)
        
        # 2. Calculate Weighted Index
        self.df['Global_Quality_Index'] = (
            (self.df['Score_Wait'] * w_wait) +
            (self.df['Score_Sat'] * w_sat) +
            (self.df['Score_Readmit'] * w_readmit)
        ).round(1)
        
        # 3. Assign Rank
        self.df['Rank'] = self.df['Global_Quality_Index'].rank(ascending=False).astype(int)
        
        # 4. Clean up output
        cols = ['Rank', 'Hospital_ID', 'Region', 'Global_Quality_Index', 
                'Avg_ER_Wait_Mins', 'Patient_Sat_Score', 'Readmission_Rate_Pct']
        
        return self.df.sort_values('Rank')[cols]