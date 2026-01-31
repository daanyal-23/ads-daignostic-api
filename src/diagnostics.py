def diagnose(row):
    issues = []

    # CTR
    if row["CTR"] < 0.01:
        severity = "High" if row["CTR"] < 0.005 else "Medium"
        issues.append({
            "issue": "Low CTR",
            "severity": severity
        })

    # CPC
    if row["CPC"] > 30:
        severity = "High" if row["CPC"] > 50 else "Medium"
        issues.append({
            "issue": "High CPC",
            "severity": severity
        })

    # Conversion Rate
    if row["ConversionRate"] < 0.05:
        severity = "High" if row["ConversionRate"] < 0.02 else "Medium"
        issues.append({
            "issue": "Low Conversion Rate",
            "severity": severity
        })

    return issues
