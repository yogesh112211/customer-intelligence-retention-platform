"""Rule-based retention suggestions. These are heuristics, not model explanations."""


def suggest_retention_actions(customer: dict) -> list[str]:
    actions = []
    if customer.get("Payment_Failures_90D", 0) >= 2:
        actions.append("Offer payment troubleshooting or flexible payment support.")
    if customer.get("Satisfaction_Score", 5) <= 2:
        actions.append("Arrange a service follow-up to understand dissatisfaction.")
    if customer.get("Days_Since_Last_Purchase", 0) >= 90:
        actions.append("Consider a targeted re-engagement message or reminder.")
    if customer.get("Support_Tickets_90D", 0) >= 5:
        actions.append("Review recent support tickets for unresolved issues.")
    if customer.get("App_Logins_30D", 999) <= 5:
        actions.append("Offer onboarding or product guidance to improve engagement.")
    if customer.get("Tenure_Months", 999) <= 6:
        actions.append("Provide early-lifecycle onboarding and check-in support.")
    return actions or ["Continue normal engagement and monitor future behaviour."]
