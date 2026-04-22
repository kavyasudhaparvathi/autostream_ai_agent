import json

def load_data():
    with open("data.json", "r") as f:
        return json.load(f)

def get_pricing_info():
    data = load_data()

    response = f"""
Basic Plan: {data['basic']['price']}
Features: {', '.join(data['basic']['features'])}

Pro Plan: {data['pro']['price']}
Features: {', '.join(data['pro']['features'])}
"""
    return response
