import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

# -----------------------------
# Configuration
# -----------------------------
platforms = ["Instagram", "Facebook", "LinkedIn", "Twitter"]
post_types = ["Image", "Video", "Carousel", "Text"]

start_date = datetime(2025, 1, 1)
end_date = datetime(2025, 5, 31)
num_posts_per_day = 3

# Engagement behavior by platform
platform_weights = {
    "Instagram": {"likes": (500, 1200), "comments": (50, 150), "shares": (30, 80), "reach": (5000, 12000)},
    "Facebook":  {"likes": (200, 700),  "comments": (20, 80),  "shares": (25, 90), "reach": (4000, 9000)},
    "LinkedIn":  {"likes": (100, 400),  "comments": (10, 60),  "shares": (10, 50), "reach": (3000, 7000)},
    "Twitter":  {"likes": (50, 200),  "comments": (5, 20),  "shares": (7, 20), "reach": (1000, 4000)}
}

data = []

# -----------------------------
# Data Generation
# -----------------------------
current_date = start_date
while current_date <= end_date:
    for _ in range(num_posts_per_day):
        platform = random.choice(platforms)
        post_type = random.choice(post_types)
        
        metrics = platform_weights[platform]
        
        likes = random.randint(*metrics["likes"])
        comments = random.randint(*metrics["comments"])
        shares = random.randint(*metrics["shares"])
        reach = random.randint(*metrics["reach"])
        
        data.append({
            "date": current_date,
            "platform": platform,
            "post_type": post_type,
            "likes": likes,
            "comments": comments,
            "shares": shares,
            "reach": reach
        })
        
    current_date += timedelta(days=1)

# -----------------------------
# Create DataFrame
# -----------------------------
df = pd.DataFrame(data)

# Engagement rate
df["engagement"] = df["likes"] + df["comments"] + df["shares"]
df["engagement_rate"] = round(df["engagement"] / df["reach"], 4)

# -----------------------------
# Save to CSV
# -----------------------------
df.to_csv("synthetic_social_media_data-1.csv", index=False)

print("Synthetic dataset created successfully!")
print(df.head())
