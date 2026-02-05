# ✈️ Flight Recommender System (Python Project)

This project is a **rule-based flight recommendation system** built using Python.  
It allows users to search for flights using **natural language input** like:

> *“DEL to Mumbai under 10000”*

Based on the input, the system returns the **top 5 best-matching flights** instead of just the cheapest ones.

---

📌 Project Objective

The main goal of this project is to:
- Understand how **real-world recommendation logic** works
- Use **data filtering and rule-based ranking**
- Convert **user text input into meaningful search results**

This project does not use Machine Learning.  
Instead, it focuses on logic, clarity, and explainability.

---

 🚀 Features Explained

1️⃣ Natural Language Input
Users can type flight queries in simple English, for example:
- `DEL to Mumbai under 10000`
- `Delhi to Bangalore 8000`

The system automatically extracts:
- Source city
- Destination city
- Budget

2️⃣ City Code and City Name Support
The system supports:
- City codes like `DEL`, `BOM`, `BLR`
- Full city names like `Delhi`, `Mumbai`, `Bangalore`

So users don’t have to follow a strict format.

3️⃣ Direct and Connecting Flights
The recommender searches for:
- **Direct flights**
- **Connecting flights** using intermediate stop cities


 4️⃣ Budget-Based Filtering
Only flights **within the user’s budget** are considered.

For example:
- If the budget is ₹10,000  
- All flights above ₹10,000 are automatically removed

 5️⃣ Top 5 Best-Matching Recommendations
Instead of showing only the cheapest flights, the system ranks flights based on:

- Preference for **direct flights**
- Fewer **number of stops**
- Price **close to the given budget**

After ranking, the system displays:
 ✅ **Top 5 best-matching flights**

This gives better and more relevant recommendations.

 6️⃣ Rule-Based Scoring System
Each flight is given a **match score** using simple rules:
- Direct flights get higher score
- More stops reduce the score
- Flights closer to budget are preferred

---

📂 Dataset Details

The project uses a CSV dataset (`final.xls`) with the following columns:

| Column Name | Description |
|------------|-------------|
| source_city | Starting city |
| destination_city | Destination city |
| stop_cities | List of intermediate cities |
| price | Ticket price |
