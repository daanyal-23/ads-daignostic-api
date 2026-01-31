from fastapi import FastAPI
from pydantic import BaseModel
from typing import List, Dict

app = FastAPI(title="Ads Diagnostic API")

# ----------- Input Schema -----------

class CampaignInput(BaseModel):
    campaign_id: int
    impressions: int
    clicks: int
    cost: float
    conversions: int

# ----------- Diagnostic Logic -----------

def diagnose_campaign(metrics: Dict) -> List[Dict]:
    issues = []

    ctr = (metrics["clicks"] / metrics["impressions"]) * 100 if metrics["impressions"] else 0
    cpc = metrics["cost"] / metrics["clicks"] if metrics["clicks"] else 0
    conversion_rate = (metrics["conversions"] / metrics["clicks"]) * 100 if metrics["clicks"] else 0

    if ctr < 1.0:
        issues.append({
            "issue": "Low CTR",
            "severity": "High" if ctr < 0.5 else "Medium",
            "metric": round(ctr, 2)
        })

    if cpc > 50:
        issues.append({
            "issue": "High CPC",
            "severity": "High" if cpc > 75 else "Medium",
            "metric": round(cpc, 2)
        })

    if conversion_rate < 2.0:
        issues.append({
            "issue": "Low Conversion Rate",
            "severity": "High" if conversion_rate < 1.0 else "Medium",
            "metric": round(conversion_rate, 2)
        })

    return issues

def recommend(issues: List[Dict]) -> List[str]:
    recs = []

    for issue in issues:
        if issue["issue"] == "Low CTR":
            recs.append("Improve ad creatives and headlines")
        elif issue["issue"] == "High CPC":
            recs.append("Refine keyword targeting or bidding strategy")
        elif issue["issue"] == "Low Conversion Rate":
            recs.append("Optimize landing page and messaging")

    return list(set(recs))

# ----------- Routes -----------

@app.get("/")
def health_check():
    return {"status": "Ads Diagnostic API is running"}

@app.post("/diagnose")
def diagnose_ads(campaign: CampaignInput):
    issues = diagnose_campaign(campaign.dict())
    recommendations = recommend(issues)

    return {
        "campaign_id": campaign.campaign_id,
        "issues": issues,
        "recommendations": recommendations
    }
