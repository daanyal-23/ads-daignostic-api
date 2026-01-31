from load_data import load_ads_data
from diagnostics import diagnose
from recommendations import recommend


def main():
    # Load ads data from CSV
    df = load_ads_data("data/ads_data.csv")

    for _, row in df.iterrows():
        # Safeguards
        impressions = row["impressions"]
        clicks = row["clicks"]
        cost = row["cost"]
        conversions = row["conversions"]

        if impressions == 0 or clicks == 0:
            print(f"\nCampaign {int(row['campaign_id'])}")
            print("Issues: ['Insufficient data']")
            print("Recommendations: []")
            continue

        # ---- Derived Google Ads metrics ----
        derived_row = {
            "campaign_id": row["campaign_id"],
            "CTR": clicks / impressions,                # e.g. 0.012 = 1.2%
            "CPC": cost / clicks,                       # cost per click
            "ConversionRate": conversions / clicks      # e.g. 0.04 = 4%
        }

        # Diagnose + Recommend
        issues = diagnose(derived_row)
        recs = recommend(issues)

        print(f"\nCampaign {int(row['campaign_id'])}")
        print("Issues:", issues)
        print("Recommendations:", recs)


if __name__ == "__main__":
    main()
