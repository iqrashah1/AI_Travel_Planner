import random

def generate_travel_plan(destination, budget, days, interests):
    try:
        days_int = int(days)
    except:
        days_int = 3
        
    try:
        budget_float = float(budget)
    except:
        budget_float = 1000.0

    activities = [
        f"Visit the most famous historical landmark in {destination}",
        f"Explore the renowned historical streets and heritage alleys of {destination}",
        f"Taste the famous authentic food of {destination} at a top local restaurant",
        f"Enjoy the breathtaking famous scenery that {destination} is known for",
        f"Check out the popular gaming and entertainment hubs in {destination}",
        f"Dine at one of the famous luxury restaurants in the heart of {destination}",
        f"Relax at {destination}'s famous premium hotels and lounges",
        f"Take a guided tour to uncover the hidden historical secrets of {destination}",
        f"Go shopping at {destination}'s most famous traditional markets",
        f"Participate in a cultural workshop unique to {destination}",
        f"Enjoy activities based on your interests: {interests} in {destination}",
        f"Attend a famous local performance or cultural show in {destination}",
        f"Go for a hike or nature walk to see {destination}'s famous scenic views",
        f"Visit the most renowned museum or art gallery in {destination}",
        f"Take a scenic boat cruise or drive around {destination}'s famous landscapes",
        f"Discover the vibrant nightlife and famous entertainment streets of {destination}",
        f"Have a relaxing afternoon at a premium spa famous in {destination}",
        f"Take a cooking class focusing on {destination}'s famous regional dishes",
        f"Go on a photography walk to capture {destination}'s stunning iconic views"
    ]
    
    mornings = [
        "Grab breakfast at a popular local cafe.",
        "Start the day early to beat the crowds.",
        "Enjoy a leisurely morning with a view.",
        "Visit a local bakery for fresh pastries.",
        "Take a morning jog or stroll along the scenic paths.",
        "Have a hearty traditional breakfast."
    ]
    
    evenings = [
        "Sunset dinner with panoramic views.",
        "Dinner at a highly-rated traditional restaurant.",
        "Relax at a cozy lounge or bar.",
        "Stroll through the illuminated city center.",
        "Enjoy a casual dinner near your hotel.",
        "Experience the vibrant street food scene.",
        "Have a sophisticated dining experience."
    ]

    day_themes = [
        "Arrival & City Orientation",
        "Historical Landmarks & Culture",
        "Nature & Outdoor Adventure",
        "Art, Museums & Creativity",
        "Local Markets & Shopping",
        "Hidden Gems & Local Secrets",
        "Food & Culinary Exploration",
        "Relaxation & Leisure",
        "Neighborhood Discovery",
        "Parks & Recreation",
        "Festivals & Local Events",
        "Scenic Views & Photography"
    ]
    random.shuffle(day_themes)

    itinerary = ""
    for day in range(1, days_int + 1):
        morning = random.choice(mornings)
        if day == 1:
            morning = "Arrive, check-in, freshen up, and get settled."
            
        evening = random.choice(evenings)
        if day == days_int and days_int > 1:
            evening = "Farewell dinner celebrating a wonderful trip!"
            
        # Pick two unique activities
        act1 = random.choice(activities)
        act2 = random.choice(activities)
        while act1 == act2:
            act2 = random.choice(activities)

        theme = day_themes[(day - 1) % len(day_themes)]

        itinerary += f"### Day {day}: {theme}\n"
        itinerary += f"- **Morning:** {morning}\n"
        itinerary += f"- **Afternoon:** {act1}. Later, {act2.lower()}.\n"
        itinerary += f"- **Evening:** {evening}\n\n"

    return f"""
# Your {days_int}-Day Trip to {destination} 🌍

**Total Budget:** ${budget}
**Your Interests:** {interests}

---

## 🌟 Trip Summary
This is a comprehensive travel itinerary created specially for you based on your preferences. Enjoy your customized trip to {destination}!

## 🏨 Hotel Recommendations
- **Budget Option:** Cozy Stay Inn (~${budget_float * 0.05:.0f}/night)
- **Mid-Range:** The {destination} Grand (~${budget_float * 0.12:.0f}/night)
- **Luxury:** Premier {destination} Hotel (~${budget_float * 0.25:.0f}/night)

## 📅 Day-by-Day Itinerary

{itinerary}

## 💰 Estimated Cost Breakdown
| Category | Budget |
|---|---|
| 🏨 Accommodation | ${(budget_float * 0.40):.2f} |
| 🍽️ Food & Dining | ${(budget_float * 0.25):.2f} |
| 🎭 Activities & Entry | ${(budget_float * 0.20):.2f} |
| 🚕 Local Transport | ${(budget_float * 0.10):.2f} |
| 🛍️ Shopping & Misc | ${(budget_float * 0.05):.2f} |
| **Total** | **${budget_float:.2f}** |
"""
