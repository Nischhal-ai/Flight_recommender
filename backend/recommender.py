import pandas as pd
import re
import ast

def flight_recommender(user_query: str, file_path: str):

    # =============================
    # 1. LOAD DATASET
    # =============================
    try:
        df = pd.read_csv(file_path)
    except Exception:
        return {"error": "Could not read dataset"}

    # =============================
    # 2. CLEAN stop_cities COLUMN
    # =============================
    def clean_stops(val):
        if isinstance(val, str):
            try:
                return ast.literal_eval(val)
            except:
                return []
        return val if isinstance(val, list) else []

    df["stop_cities"] = df["stop_cities"].apply(clean_stops)
    df = df[df["price"] > 0]

    # =============================
    # 3. CITY MAPPING
    # =============================
    CITY_MAP = {
        "DEL": "Delhi", "BOM": "Mumbai", "COK": "Cochin",
        "BLR": "Bangalore", "HYD": "Hyderabad", "CCU": "Kolkata",
        "LKO": "Lucknow", "GWL": "Gwalior", "IDR": "Indore"
    }
    REVERSE_MAP = {v.lower(): v for v in CITY_MAP.values()}

    # =============================
    # 4. PARSE USER QUERY
    # =============================
    query = user_query.lower()

    nums = re.findall(r"\d+", query)
    budget = float(nums[-1]) if nums else None

    tokens = re.findall(r"\b\w+\b", query)

    found_cities = []
    for t in tokens:
        if t.upper() in CITY_MAP:
            found_cities.append(CITY_MAP[t.upper()])
        elif t in REVERSE_MAP:
            found_cities.append(t.capitalize())

    unique_cities = []
    for c in found_cities:
        if c not in unique_cities:
            unique_cities.append(c)

    if len(unique_cities) < 2:
        return {"error": "Could not detect source and destination"}

    start, end = unique_cities[0], unique_cities[1]

    # =============================
    # 5. SEARCH DIRECT + CONNECTING
    # =============================
    mask = df.apply(
        lambda r:
        (r["source_city"] == start or start in r["stop_cities"]) and
        (r["destination_city"] == end or end in r["stop_cities"]),
        axis=1
    )

    results = df[mask].copy()

    # =============================
    # 6. APPLY BUDGET FILTER
    # =============================
    if budget:
        results = results[results["price"] <= budget]

    if results.empty:
        return {"message": "No flights found"}

    # =============================
    # 7. MATCH SCORE CALCULATION
    # =============================
    def compute_score(row):
        stops = len(row["stop_cities"])
        is_direct = 1 if stops == 0 else 0
        budget_diff = abs(budget - row["price"]) if budget else 0

        score = (
            50 * is_direct
            - 10 * stops
            - (budget_diff / 100)
        )
        return score

    results["match_score"] = results.apply(compute_score, axis=1)

    # =============================
    # 8. REMOVE DUPLICATES
    # =============================
    results["stop_key"] = results["stop_cities"].apply(tuple)
    results = results.drop_duplicates(
        subset=["source_city", "destination_city", "stop_key", "price"]
    )

    # =============================
    # 9. TOP 5 RESULTS
    # =============================
    top_5 = results.sort_values(
        by="match_score",
        ascending=False
    ).head(5)

    # =============================
    # 10. RETURN RESPONSE
    # =============================
    return {
        "source": start,
        "destination": end,
        "recommendations": top_5[
            ["source_city", "destination_city", "stop_cities", "price"]
        ].to_dict(orient="records")
    }