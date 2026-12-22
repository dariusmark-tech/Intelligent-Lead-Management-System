
import json
import random

# Make the dataset reproducible
random.seed(7)

FIRST = [
    "Ana", "Ben", "Carla", "Dino", "Elena",
    "Farah", "Gio", "Hana", "Ivan", "Joy"
]

LAST = [
    "Reyes", "Santos", "Cruz", "Tan", "Lim",
    "Garcia", "Ramos", "Diaz", "Lopez", "Perez"
]

COMPANIES = [
    "Northwind", "Acme", "Globex",
    "Initech", "Umbrella", "Hooli"
]

COUNTRIES = ["PH", "US", "SG", "JP", "AU"]

LONG = {
    "PH": "Philippines",
    "US": "USA",
    "SG": "Singapore",
    "JP": "Japan",
    "AU": "Australia"
}


def lead(i, domain="example.com"):
    f = random.choice(FIRST)
    l = random.choice(LAST)

    return {
        "first_name": f,
        "last_name": l,
        "email": f"{f}.{l}.{i}@{domain}".lower(),
        "company": f"{random.choice(COMPANIES)} {i}",
        "phone": f"09{random.randint(100000000, 999999999)}",
        "country": random.choice(COUNTRIES),
        "company_size": random.choice([5, 20, 80, 250, 1200]),
        "source": random.choice(["web", "referral", "event"]),
    }


def messy(r):
    """Same lead, different key names and formats."""

    p = r["phone"]

    return {
        "Full Name": (
            f"{r['first_name'].upper()} "
            f"{r['last_name'].lower()}"
        ),
        "E-mail": f"  {r['email'].upper()} ",
        "Company Name": r["company"],
        "Phone Number": f"+63 {p[1:4]}-{p[4:7]}-{p[7:]}",
        "Country": LONG[r["country"]],
        "Employees": f"{r['company_size']}+",
        "Source": r["source"].upper(),
    }


# 78 clean and unique leads
leads = [lead(i) for i in range(1, 79)]

# 2 leads that will always fail the scoring API
leads += [
    lead(100 + i, "always-fail.test")
    for i in range(2)
]

# Convert 15 leads into messy but valid formats
for i in range(15):
    leads[i] = messy(leads[i])

# Create 10 duplicates with different email formatting
for i in range(10):
    d = dict(leads[20 + i])
    d["email"] = "  " + d["email"].upper() + " "
    leads.append(d)

# Create 10 invalid leads
bad = [lead(200 + i) for i in range(10)]

# Four missing emails
for r in bad[:4]:
    r.pop("email")

# Three invalid email addresses
for r in bad[4:7]:
    r["email"] = "not-an-email"

# Two missing company names
for r in bad[7:9]:
    r.pop("company")

# One lead with missing first and last names
bad[9]["first_name"] = ""
bad[9]["last_name"] = ""

leads += bad

# Shuffle all records
random.shuffle(leads)

# Save the JSON file in the project root
with open("test_leads_100.json", "w", encoding="utf-8") as f:
    json.dump({"leads": leads}, f, indent=2)

print(f"{len(leads)} leads written successfully.")
print("Output: test_leads_100.json")
