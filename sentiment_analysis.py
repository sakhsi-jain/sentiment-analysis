# Sentiment Analysis - Customer Reviews
# Author: Sakshi Jain

# Reviews list
reviews = [
    "I love this product!",
    "This is terrible.",
    "It is okay.",
    "Amazing quality!",
    "Very bad experience.",
    "Not bad, pretty good.",
    "Worst product ever.",
    "Highly recommended!",
    "Average, nothing special.",
    "Excellent! Will buy again."
]

# Keywords
positive = ["love", "amazing", "excellent", "good", "great", "recommended"]
negative = ["terrible", "bad", "worst", "poor", "horrible"]

# Analyze
print("SENTIMENT ANALYSIS RESULTS")
print("-" * 40)

for review in reviews:
    words = review.lower().split()
    
    if any(word in words for word in positive):
        result = "POSITIVE 😊"
    elif any(word in words for word in negative):
        result = "NEGATIVE 😞"
    else:
        result = "NEUTRAL 😐"
    
    print(f"{review}")
    print(f"Sentiment: {result}")
    print("-" * 40)
