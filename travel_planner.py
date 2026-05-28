# AI-Based Travel Planner
# Simple rule-based recommendation system using dictionaries
# BTech Mini Project

# ── Knowledge Base ──────────────────────────────────────────────────────────

cities = {
    "goa": {
        "places": {
            "beaches":    ["Baga Beach", "Calangute Beach", "Anjuna Beach"],
            "adventure":  ["Dudhsagar Falls", "Scuba Diving at Grande Island"],
            "culture":    ["Basilica of Bom Jesus", "Se Cathedral", "Old Goa Museum"],
            "food":       ["Saturday Night Market"],
            "shopping":   ["Mapusa Market", "Anjuna Flea Market"],
        },
        "food_spots": {
            "budget":   ["Cafe Bhonsle", "Ritz Classic", "local beach shacks"],
            "mid":      ["Fisherman's Wharf", "Vinayak Family Restaurant"],
            "luxury":   ["Cavatina", "Meat Loves Salt", "Martin's Corner"],
        },
        "hotels": {
            "budget":   ("Zostel Goa / Backpacker Hostels",  600),
            "mid":      ("Lemon Tree Hotel / Ibis Styles",  3500),
            "luxury":   ("Taj Holiday Village / W Goa",    12000),
        },
        "cost_per_day": {"budget": 1500, "mid": 4000, "luxury": 10000},
    },

    "delhi": {
        "places": {
            "culture":    ["Red Fort", "Qutub Minar", "Humayun's Tomb"],
            "food":       ["Chandni Chowk Food Walk", "Paranthe Wali Gali"],
            "shopping":   ["Sarojini Nagar Market", "Connaught Place", "Lajpat Nagar"],
            "adventure":  ["Aravalli Biodiversity Park cycling"],
            "beaches":    [],
        },
        "food_spots": {
            "budget":   ["Karim's (Jama Masjid)", "Haldiram's", "street chaat stalls"],
            "mid":      ["Indian Accent Cafe", "Gulati Restaurant"],
            "luxury":   ["Indian Accent", "Dum Pukht", "Varq"],
        },
        "hotels": {
            "budget":   ("Zostel Delhi / Moustache Hostel",  700),
            "mid":      ("Ibis Aerocity / Lemon Tree Premier", 3000),
            "luxury":   ("The Leela Palace / ITC Maurya",   15000),
        },
        "cost_per_day": {"budget": 1200, "mid": 3500, "luxury": 9000},
    },

    "manali": {
        "places": {
            "adventure":  ["Rohtang Pass", "Solang Valley", "Paragliding at Dobhi"],
            "culture":    ["Hadimba Devi Temple", "Manu Temple", "Old Manali"],
            "nature":     ["Beas River walk", "Jogini Waterfall trek"],
            "food":       ["Mall Road food stalls"],
            "beaches":    [],
        },
        "food_spots": {
            "budget":   ["Chopsticks", "Cafe 1947", "dhabas on Mall Road"],
            "mid":      ["Johnson's Cafe", "Drifter's Inn"],
            "luxury":   ["Il Forno", "Casa Bella Vista"],
        },
        "hotels": {
            "budget":   ("Backpacker Panda / local guesthouses",  500),
            "mid":      ("Hotel Snowflake / Club House",          2500),
            "luxury":   ("Span Resort / The Himalayan",           8000),
        },
        "cost_per_day": {"budget": 1000, "mid": 3000, "luxury": 8000},
    },

    "jaipur": {
        "places": {
            "culture":    ["Amber Fort", "City Palace", "Jantar Mantar", "Hawa Mahal"],
            "shopping":   ["Johari Bazaar", "Bapu Bazaar", "Tripolia Market"],
            "food":       ["Rawat Misthan Bhandar", "LMB Hotel sweets"],
            "adventure":  ["Hot air balloon ride", "Nahargarh Fort trek"],
            "beaches":    [],
        },
        "food_spots": {
            "budget":   ["Rawat Kachori", "Lassiwala", "street dal baati"],
            "mid":      ["Peacock Rooftop Restaurant", "Natraj Restaurant"],
            "luxury":   ["Suvarna Mahal", "Hari Mahal"],
        },
        "hotels": {
            "budget":   ("Moustache Jaipur / Zostel",       650),
            "mid":      ("Hilton Garden Inn / Clarks Amer", 3200),
            "luxury":   ("Rambagh Palace / Taj Jai Mahal", 14000),
        },
        "cost_per_day": {"budget": 1100, "mid": 3200, "luxury": 9500},
    },
}

# interest keywords → category mapping
interest_map = {
    "beach":    "beaches",
    "beaches":  "beaches",
    "swim":     "beaches",
    "history":  "culture",
    "culture":  "culture",
    "heritage": "culture",
    "temple":   "culture",
    "fort":     "culture",
    "adventure":"adventure",
    "trek":     "adventure",
    "hike":     "adventure",
    "sports":   "adventure",
    "food":     "food",
    "eat":      "food",
    "foodie":   "food",
    "street food":"food",
    "shop":     "shopping",
    "shopping": "shopping",
    "market":   "shopping",
    "nature":   "nature",
    "hills":    "nature",
    "waterfall":"nature",
}


# ── Helper functions ─────────────────────────────────────────────────────────

def get_budget_tier(budget_input):
    b = int(budget_input)
    if b < 10000:
        return "budget"
    elif b < 30000:
        return "mid"
    else:
        return "luxury"

def match_interests(user_interests, city_places):
    categories = set()
    for word in user_interests.lower().split(","):
        word = word.strip()
        for key, cat in interest_map.items():
            if key in word:
                categories.add(cat)

    # collect matching places
    matched = []
    for cat in categories:
        if cat in city_places and city_places[cat]:
            matched.extend(city_places[cat])

    # fallback: if nothing matched, show first two categories
    if not matched:
        for cat, places in city_places.items():
            if places:
                matched.extend(places[:2])
                if len(matched) >= 4:
                    break
    return matched[:6]  # max 6 suggestions

def estimate_total(tier, days, hotel_cost_per_night):
    daily = cities  # just used as placeholder below (overridden per city)
    return hotel_cost_per_night * days

def print_separator():
    print("\n" + "─" * 50)


# ── Main Program ─────────────────────────────────────────────────────────────

def main():
    print("=" * 50)
    print("      AI-BASED TRAVEL PLANNER")
    print("      Simple Recommendation System")
    print("=" * 50)

    # ── Input ──
    city_input = input("\nEnter city (Goa / Delhi / Manali / Jaipur): ").strip().lower()

    if city_input not in cities:
        print(f"\n Sorry, '{city_input}' is not in our database.")
        print(" Available cities: Goa, Delhi, Manali, Jaipur")
        return

    try:
        budget = int(input("Enter total budget (in ₹): ").strip())
        if budget <= 0:
            raise ValueError
    except ValueError:
        print(" Invalid budget. Please enter a positive number.")
        return

    interests = input("Enter interests (e.g. beaches, food, adventure, culture, shopping): ").strip()

    try:
        days = int(input("Number of days: ").strip())
        if days <= 0:
            raise ValueError
    except ValueError:
        print(" Invalid number of days.")
        return

    # ── Logic ──
    tier    = get_budget_tier(budget)
    data    = cities[city_input]
    places  = match_interests(interests, data["places"])
    food    = data["food_spots"][tier]
    hotel_name, hotel_cost = data["hotels"][tier]
    daily_misc = data["cost_per_day"][tier]

    hotel_total = hotel_cost * days
    misc_total  = daily_misc * days
    total_est   = hotel_total + misc_total

    # ── Output ──
    print_separator()
    print(f"  TRAVEL PLAN FOR {city_input.upper()}  |  {days} Days  |  {tier.upper()} Budget")
    print_separator()

    print("\n RECOMMENDED PLACES TO VISIT:")
    if places:
        for i, place in enumerate(places, 1):
            print(f"   {i}. {place}")
    else:
        print("   No specific matches — explore the city freely!")

    print("\n RECOMMENDED FOOD SPOTS:")
    for spot in food:
        print(f"   • {spot}")

    print("\n SUGGESTED HOTEL TYPE:")
    print(f"   {hotel_name}")
    print(f"   Approx. ₹{hotel_cost:,} per night")

    print("\n ESTIMATED COST BREAKDOWN:")
    print(f"   Hotel ({days} nights)     : ₹{hotel_total:,}")
    print(f"   Food + Travel + Entry  : ₹{misc_total:,}")
    print(f"   ─────────────────────────")
    print(f"   Total Estimate         : ₹{total_est:,}")

    if total_est > budget:
        gap = total_est - budget
        print(f"\n  Budget Warning: You may need ₹{gap:,} more.")
        print("   Tip: Consider a cheaper hotel or reduce days.")
    else:
        leftover = budget - total_est
        print(f"\n  You're within budget! ~₹{leftover:,} left for shopping/extras.")

    print_separator()
    print("  Plan generated. Have a great trip!\n")


if __name__ == "__main__":
    main()