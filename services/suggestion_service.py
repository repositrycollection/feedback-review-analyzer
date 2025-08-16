def generate_suggestion(topics: list, sentiment: str) -> str:
    if "1 star" in sentiment or "2 stars" in sentiment:
        if "battery" in topics:
            return "Consider improving battery life or optimizing power usage."
        elif "performance" in topics:
            return "Enhance system responsiveness and reduce lag."
        else:
            return "Review general feedback for usability improvements."
    elif "3 stars" in sentiment:
        return "Product is acceptable but could benefit from minor enhancements."
    else:
        return "Product is performing well. Continue monitoring user feedback."

