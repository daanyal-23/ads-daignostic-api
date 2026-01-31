def recommend(issues):
    recs = []

    if "Low CTR" in issues:
        recs.append("Improve ad creatives and headlines")
    if "High CPC" in issues:
        recs.append("Refine keyword targeting or bidding strategy")
    if "Low Conversion Rate" in issues:
        recs.append("Optimize landing page and messaging")

    return recs
