def recommend(interest, opportunities):

    recommended = []

    for opp in opportunities:

        if interest.lower() in opp["title"].lower():
            recommended.append(opp)

    if not recommended:
        recommended = opportunities

    return recommended