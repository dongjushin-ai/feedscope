def classify_text(text):
    text_lower = text.lower()

    left_words = [
        "democrat", "biden", "liberal", "progressive",
        "left", "climate", "equality"
    ]

    right_words = [
        "republican", "trump", "maga", "conservative",
        "right", "patriot", "border"
    ]

    aggressive_words = [
        "destroy", "corrupt", "traitor", "evil", "liar",
        "criminal", "fake", "hate", "stupid", "radical"
    ]

    left_count = 0
    right_count = 0
    aggression_count = 0

    for word in left_words:
        if word in text_lower:
            left_count += 1

    for word in right_words:
        if word in text_lower:
            right_count += 1

    for word in aggressive_words:
        if word in text_lower:
            aggression_count += 1

    if right_count > left_count:
        orientation = "right"
        orientation_score = min(1.0, 0.3 + 0.2 * right_count)
    elif left_count > right_count:
        orientation = "left"
        orientation_score = max(-1.0, -0.3 - 0.2 * left_count)
    else:
        orientation = "center"
        orientation_score = 0.0

    aggression_score = min(1.0, aggression_count / 3)
    extremity_score = abs(orientation_score) * (0.5 + aggression_score / 2)

    return {
        "orientation": orientation,
        "orientation_score": orientation_score,
        "aggression_score": aggression_score,
        "extremity_score": extremity_score
    }