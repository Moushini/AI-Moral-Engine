def moral_engine(candidate):

    score = candidate["score"]
    gender = candidate["gender"]
    experience = candidate["experience"]

    risk_score = 0

    if score < 60:
        return "Rejected: Low performance score"

    if gender not in ["Male", "Female", "Other"]:
        risk_score += 1

    if experience < 1:
        risk_score += 1

    if risk_score >= 2:
        return "Decision Flagged for Human Review (Ethical Concern)"

    return "Approved by Moral Engine"


# Example Candidate
candidate1 = {
    "score": 75,
    "gender": "Female",
    "experience": 2
}
candidate2 = {
    "score": 25,
    "gender": "Male",
    "experience": 1
}
candidate3 = {
    "score": 75,
    "gender": "unknown",
    "experience": 0
}

print(moral_engine(candidate1))
print(moral_engine(candidate2))
print(moral_engine(candidate3))
