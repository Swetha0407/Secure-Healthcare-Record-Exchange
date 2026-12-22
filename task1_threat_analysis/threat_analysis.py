
# Task 1: Evaluate Threats, Attacks and Risks
# Secure Healthcare Record Exchange System

attacks = [
    {
        "name": "Eavesdropping",
        "type": "Passive",
        "likelihood": 4,
        "impact": 4
    },
    {
        "name": "Traffic Analysis",
        "type": "Passive",
        "likelihood": 3,
        "impact": 2
    },
    {
        "name": "Message Modification",
        "type": "Active",
        "likelihood": 4,
        "impact": 5
    },
    {
        "name": "Masquerade",
        "type": "Active",
        "likelihood": 3,
        "impact": 5
    },
    {
        "name": "Replay Attack",
        "type": "Active",
        "likelihood": 3,
        "impact": 5
    },
    {
        "name": "Denial of Service",
        "type": "Active",
        "likelihood": 3,
        "impact": 4
    },
    {
        "name": "Insider Data Theft",
        "type": "Passive",
        "likelihood": 4,
        "impact": 4
    },
    {
        "name": "Unauthorized Access",
        "type": "Active",
        "likelihood": 3,
        "impact": 5
    }
]

# Calculate risk scores
for attack in attacks:
    attack["risk_score"] = (
        attack["likelihood"] * attack["impact"]
    )

# Sort attacks by descending risk score
ranked_attacks = sorted(
    attacks,
    key=lambda x: x["risk_score"],
    reverse=True
)

print("=" * 75)
print("HEALTHCARE NETWORK - SECURITY RISK ASSESSMENT")
print("=" * 75)

print(
    f"{'Rank':<6}{'Attack':<25}{'Type':<12}"
    f"{'Likelihood':<13}{'Impact':<10}{'Risk Score'}"
)

print("-" * 75)

for rank, attack in enumerate(ranked_attacks, start=1):
    print(
        f"{rank:<6}"
        f"{attack['name']:<25}"
        f"{attack['type']:<12}"
        f"{attack['likelihood']:<13}"
        f"{attack['impact']:<10}"
        f"{attack['risk_score']}"
    )

print("=" * 75)

print("\nHIGHEST PRIORITY ATTACK:")
print(ranked_attacks[0]["name"])
print("Risk Score:", ranked_attacks[0]["risk_score"])
