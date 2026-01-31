import pandas as pd

def fetch_campaign_data():
    # Simulating SQL query output
    query_result = [
        {"campaign_id": 101, "ctr": 0.8, "cpc": 45, "conversion_rate": 1.5},
        {"campaign_id": 102, "ctr": 0.4, "cpc": 80, "conversion_rate": 0.9},
        {"campaign_id": 103, "ctr": 2.1, "cpc": 30, "conversion_rate": 3.2},
    ]

    return pd.DataFrame(query_result)
