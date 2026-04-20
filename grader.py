def grade(pred: dict, truth: dict):
    score = 0.0
    
    # Matching Logic
    if pred["category"] == truth["category"]: score += 0.4
    if pred["priority"] == truth["priority"]: score += 0.3
    if pred["action"] == truth["action"]: score += 0.3

    # CRITICAL PENALTY: 
    # If the truth is URGENT but the agent says SPAM, we penalize heavily.
    if truth["category"] == "urgent" and pred["category"] == "spam":
        score -= 1.0 

    return max(0.0, round(score, 2))