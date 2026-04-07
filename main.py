import json

def get_company_data(company_name):
    # In a real app, this is where you'd call a 'Search API'
    # For now, we are creating a "Mock" response
    data = {
        "company": {
            "name": company_name,
            "website": f"https://www.{company_name.lower()}.com",
            "industry": "Technology",
            "location": "San Francisco, CA"
        },
        "executives": [
            {
                "name": "John Doe",
                "title": "CEO",
                "email": {"value": f"john@{company_name.lower()}.com", "confidence": "Medium"}
            }
        ]
    }
    return json.dumps(data, indent=4)

# Test it
print(get_company_data("Stripe"))
