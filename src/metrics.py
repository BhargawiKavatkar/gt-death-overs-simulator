import pandas as pd

def expected_runs_per_over(df, bowler):
    """
    Calculate expected runs conceded per over by a bowler.
    """
    mean_runs_per_ball = df[df['Bowler'] == bowler]['Runs From Ball'].mean()
    if pd.isna(mean_runs_per_ball):
        return None
    return mean_runs_per_ball * 6

def wicket_probability_per_ball(df, bowler):
    """
    Calculate wicket probability per ball by a bowler.
    """
    prob = df[df['Bowler'] == bowler]['Wicket'].mean()
    if pd.isna(prob):
        return 0
    return prob

def get_bowlers_list(df):
    """
    Return a sorted list of unique bowlers in the dataframe.
    """
    return sorted(df['Bowler'].unique())

def clutch_metric(df, bowler, pressure_filter):
    """
    Example clutch metric: Expected runs in pressure situations.
    pressure_filter is a boolean Series selecting pressure balls.
    """
    pressure_df = df[pressure_filter]
    return expected_runs_per_over(pressure_df, bowler)
