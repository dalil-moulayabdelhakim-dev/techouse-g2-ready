import json

# 1. UNIFIED DATASET WITH LOCATION ZONES & DURATIONS
# Zones: "Bechar", "Taghit", "Kenadsa"
places_and_activities = [
    # LANDMARKS
    {"id": "lm_01", "name": "Old Ksar of Béchar", "type": "Landmark", "zone": "Bechar", "category": "Culture", "cost": 0, "duration": 1.5},
    {"id": "lm_02", "name": "Grand Mosque of Béchar", "type": "Landmark", "zone": "Bechar", "category": "Architecture", "cost": 0, "duration": 1.0},
    {"id": "lm_03", "name": "Ksar of Taghit & Dunes", "type": "Landmark", "zone": "Taghit", "category": "Culture", "cost": 200, "duration": 2.5},
    {"id": "lm_04", "name": "Rock Engravings of Taghit", "type": "Landmark", "zone": "Taghit", "category": "Archaeology", "cost": 0, "duration": 1.5},
    {"id": "lm_05", "name": "Ksar & Zaouia of Kenadsa", "type": "Landmark", "zone": "Kenadsa", "category": "Culture", "cost": 0, "duration": 2.0},
    {"id": "lm_06", "name": "Béchar Palmeraie (Oasis)", "type": "Landmark", "zone": "Bechar", "category": "Nature", "cost": 0, "duration": 2.0},
    {"id": "lm_07", "name": "Jebel Béchar Lookout", "type": "Landmark", "zone": "Bechar", "category": "Nature", "cost": 0, "duration": 2.0},
    {"id": "lm_08", "name": "Centre de l'Artisanat", "type": "Landmark", "zone": "Bechar", "category": "Culture", "cost": 0, "duration": 1.0},
    {"id": "lm_09", "name": "Beni Ounif Ksar", "type": "Landmark", "zone": "Beni Ounif", "category": "Culture", "cost": 0, "duration": 2.0},
    {"id": "lm_10", "name": "Parc de Loisirs Béchar", "type": "Landmark", "zone": "Bechar", "category": "Leisure", "cost": 100, "duration": 2.0},
    
    # ACTIVITIES
    {"id": "act_01", "name": "Camel Trekking at Taghit", "type": "Activity", "zone": "Taghit", "category": "Adventure", "cost": 1500, "duration": 1.5},
    {"id": "act_02", "name": "Sandboarding Great Dune", "type": "Activity", "zone": "Taghit", "category": "Adventure", "cost": 1000, "duration": 2.0},
    {"id": "act_03", "name": "4x4 Desert Safari", "type": "Activity", "zone": "Taghit", "category": "Adventure", "cost": 12000, "duration": 4.0},
    {"id": "act_04", "name": "Desert Bivouac & Stargazing", "type": "Activity", "zone": "Taghit", "category": "Camping", "cost": 4500, "duration": 8.0},
    {"id": "act_05", "name": "Kenadsa Guided History Walk", "type": "Activity", "zone": "Kenadsa", "category": "Culture", "cost": 2500, "duration": 2.5},
    {"id": "act_06", "name": "Diwan/Gnawa Music Night", "type": "Activity", "zone": "Bechar", "category": "Culture", "cost": 1500, "duration": 3.0},
    {"id": "act_07", "name": "Saoura Traditional Food Tasting", "type": "Activity", "zone": "Bechar", "category": "Food", "cost": 2000, "duration": 1.5},
    {"id": "act_08", "name": "Sunset Hike on Jebel Béchar", "type": "Activity", "zone": "Bechar", "category": "Nature", "cost": 0, "duration": 2.0},
    {"id": "act_09", "name": "Petroglyphs Field Trip", "type": "Activity", "zone": "Taghit", "category": "Archaeology", "cost": 3000, "duration": 3.0},
    {"id": "act_10", "name": "Souk Shopping (Dates & Spices)", "type": "Activity", "zone": "Bechar", "category": "Shopping", "cost": 500, "duration": 1.5},
    {"id": "act_11", "name": "Saharan Tea Making Ceremony", "type": "Activity", "zone": "Bechar", "category": "Culture", "cost": 800, "duration": 1.0},
    {"id": "act_12", "name": "Quad Biking in Desert", "type": "Activity", "zone": "Taghit", "category": "Adventure", "cost": 4000, "duration": 1.5},
    {"id": "act_13", "name": "Architectural Photo Walk", "type": "Activity", "zone": "Kenadsa", "category": "Culture", "cost": 1200, "duration": 2.0},
    {"id": "act_14", "name": "Mountain Biking in Oasis", "type": "Activity", "zone": "Bechar", "category": "Nature", "cost": 1500, "duration": 2.5},
    {"id": "act_15", "name": "Family Picnic by Oued Saoura", "type": "Activity", "zone": "Bechar", "category": "Leisure", "cost": 0, "duration": 2.5}
]


# 2. ROUTE GENERATION ALGORITHM
def generate_itinerary(user_budget, user_interests, max_hours=8.0, preferred_zone=None):
    """
    Greedy Heuristic Route Generator with Multi-Factor Scoring
    """
    scored_items = []
    
    # Step A: Filter & Score every item
    for item in places_and_activities:
        # Ignore items that individually exceed budget
        if item["cost"] > user_budget:
            continue
            
        score = 0.0
        
        # Interest match score (+10 per matched category)
        if item["category"].lower() in [i.lower() for i in user_interests]:
            score += 10.0
        else:
            score += 1.0  # Base score for general exploration
            
        # Geographic consistency bonus (+5 if in preferred zone)
        if preferred_zone and item["zone"].lower() == preferred_zone.lower():
            score += 5.0
            
        # Value-for-cost ratio (AI heuristic: higher quality per DZD)
        cost_factor = 1.0 if item["cost"] == 0 else item["cost"]
        efficiency = score / (cost_factor ** 0.5)  # Square root dampens extreme price gaps
        
        scored_items.append({
            "item": item,
            "score": score,
            "efficiency": efficiency
        })
        
    # Step B: Sort by efficiency (Highest value items first)
    scored_items.sort(key=lambda x: x["efficiency"], reverse=True)
    
    # Step C: Greedy Selection fitting Budget and Time limits
    itinerary = []
    current_cost = 0
    current_time = 0.0
    
    for candidate in scored_items:
        place = candidate["item"]
        
        if (current_cost + place["cost"] <= user_budget) and (current_time + place["duration"] <= max_hours):
            itinerary.append(place)
            current_cost += place["cost"]
            current_time += place["duration"]
            
    # Step D: Chronological Sequencing (Group by zone to avoid long travel back-and-forth)
    itinerary.sort(key=lambda x: x["zone"])
    
    return itinerary, current_cost, current_time


# 3. INTERACTIVE TERMINAL APP
def main():
    print("=" * 55)
    print("   AI ITINERARY GENERATOR - WILAYA 08 (BÉCHAR)   ")
    print("=" * 55)
    
    # User Inputs
    try:
        budget = float(input("\n1. Enter your Max Budget (in DZD, e.g. 3500): "))
    except ValueError:
        budget = 3000.0
        print("Using default: 3,000 DZD")
        
    print("\nAvailable Categories: Adventure, Culture, Nature, Food, Shopping, Leisure")
    interests_raw = input("2. Enter your interests (comma-separated, e.g. Culture, Nature): ")
    interests = [cat.strip() for cat in interests_raw.split(",") if cat.strip()]
    if not interests:
        interests = ["Culture"]
        
    print("\nZones: Bechar, Taghit, Kenadsa (or press Enter for Any)")
    zone_choice = input("3. Target Area: ").strip()
    preferred_zone = zone_choice if zone_choice else None
    
    # Run Algorithm
    route, total_cost, total_time = generate_itinerary(
        user_budget=budget,
        user_interests=interests,
        max_hours=7.5,
        preferred_zone=preferred_zone
    )
    
    # Display Output
    print("\n" + "=" * 55)
    print("               YOUR GENERATED ROUTE              ")
    print("=" * 55)
    
    if not route:
        print("No route could be generated with these constraints. Try increasing the budget!")
        return
        
    start_hour = 9.0  # 09:00 AM
    for i, stop in enumerate(route, 1):
        end_hour = start_hour + stop["duration"]
        
        start_str = f"{int(start_hour):02d}:{int((start_hour%1)*60):02d}"
        end_str = f"{int(end_hour):02d}:{int((end_hour%1)*60):02d}"
        
        price_str = "FREE" if stop["cost"] == 0 else f"{stop['cost']} DZD"
        
        print(f"Stop {i} [{start_str} - {end_str}] ({stop['zone']})")
        print(f"  * {stop['name']} ({stop['type']})")
        print(f"  * Category: {stop['category']} | Cost: {price_str}")
        print(f"  * Duration: {stop['duration']} hrs\n")
        
        start_hour = end_hour + 0.5  # Add 30 minutes travel/rest between stops
        
    print("-" * 55)
    print(f"TOTAL ESTIMATED BUDGET: {total_cost} DZD / {budget} DZD")
    print(f"TOTAL DURATION:         {total_time} Hours of Activities")
    print("=" * 55)

if __name__ == "__main__":
    main()