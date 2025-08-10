# src/simulate.py

def simulate_scenario(df, bowlers):
    """
    Simple simulation:
    - For each bowler, calculate mean runs per over (from your data)
    - Sum runs for 4 overs (one per bowler)
    - Sum wickets per bowler (mean wickets per over * 4)
    """
    runs_per_bowler = []
    wickets_per_bowler = []
    
    for bowler in bowlers:
        bowler_data = df[df['Bowler'] == bowler]
        if bowler_data.empty:
            runs_per_bowler.append(24)  # default high runs if no data
            wickets_per_bowler.append(0)
            continue
        
        # Calculate mean runs per ball * 6 = per over
        mean_runs_over = bowler_data['Runs From Ball'].mean() * 6
        runs_per_bowler.append(mean_runs_over)
        
        # Calculate mean wickets per ball * 6 = wickets per over
        mean_wickets_over = bowler_data['Wicket'].mean() * 6
        wickets_per_bowler.append(mean_wickets_over)
    
    total_runs = sum(runs_per_bowler)
    total_wickets = sum(wickets_per_bowler)
    
    return total_runs, total_wickets

