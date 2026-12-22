
# Task 3: Bell-LaPadula Access Control Model
# Secure Healthcare Record Exchange

LEVELS = {
    "Public": 1,
    "Restricted": 2,
    "Confidential": 3,
    "Secret": 4,
    "Top Secret": 5
}

subjects = {
    "Medical Director": {
        "level": "Top Secret",
        "compartments": {"Clinical", "Billing", "Administration"}
    },
    "Specialist Doctor": {
        "level": "Secret",
        "compartments": {"Clinical"}
    },
    "Nurse": {
        "level": "Confidential",
        "compartments": {"Clinical"}
    },
    "Lab Staff": {
        "level": "Confidential",
        "compartments": {"Clinical"}
    },
    "Billing Staff": {
        "level": "Restricted",
        "compartments": {"Billing"}
    },
    "Patient": {
        "level": "Public",
        "compartments": {"Patient"}
    }
}

objects = {
    "Diagnostic Report": {
        "level": "Secret",
        "compartments": {"Clinical"}
    },
    "Allergy Record": {
        "level": "Secret",
        "compartments": {"Clinical"}
    },
    "Nursing Observation": {
        "level": "Confidential",
        "compartments": {"Clinical"}
    },
    "Laboratory Report": {
        "level": "Confidential",
        "compartments": {"Clinical"}
    },
    "Billing Invoice": {
        "level": "Restricted",
        "compartments": {"Billing"}
    },
    "Discharge Instructions": {
        "level": "Public",
        "compartments": {"Patient"}
    }
}


def can_read(subject, obj):
    s = subjects[subject]
    o = objects[obj]

    level_allowed = LEVELS[s["level"]] >= LEVELS[o["level"]]

    compartment_allowed = (
        s["compartments"].issuperset(o["compartments"])
    )

    return level_allowed and compartment_allowed


def can_write(subject, obj):
    s = subjects[subject]
    o = objects[obj]

    level_allowed = LEVELS[o["level"]] >= LEVELS[s["level"]]

    compartment_allowed = (
        o["compartments"].issuperset(s["compartments"])
    )

    return level_allowed and compartment_allowed


requests = [
    ("Specialist Doctor", "Laboratory Report", "READ"),
    ("Nurse", "Allergy Record", "READ"),
    ("Billing Staff", "Billing Invoice", "READ"),
    ("Specialist Doctor", "Diagnostic Report", "WRITE"),
    ("Specialist Doctor", "Billing Invoice", "WRITE"),
    ("Medical Director", "Diagnostic Report", "READ"),
    ("Nurse", "Nursing Observation", "WRITE"),
    ("Patient", "Discharge Instructions", "READ")
]

print("=" * 85)
print("BELL-LAPADULA HEALTHCARE ACCESS CONTROL SIMULATOR")
print("=" * 85)

allowed_count = 0
denied_count = 0

for number, (subject, obj, operation) in enumerate(requests, 1):

    if operation == "READ":
        allowed = can_read(subject, obj)
        property_name = "Simple Security Property (No Read Up)"
    else:
        allowed = can_write(subject, obj)
        property_name = "Star Property (No Write Down)"

    decision = "ALLOW" if allowed else "DENY"

    if allowed:
        allowed_count += 1
    else:
        denied_count += 1

    print(f"\nRequest {number}")
    print(f"Subject   : {subject}")
    print(f"Object    : {obj}")
    print(f"Operation : {operation}")
    print(f"Rule      : {property_name}")
    print(f"Decision  : {decision}")

print("\n" + "=" * 85)
print("ACCESS CONTROL SUMMARY")
print("=" * 85)
print("Total Requests :", len(requests))
print("Allowed        :", allowed_count)
print("Denied         :", denied_count)
print("=" * 85)
