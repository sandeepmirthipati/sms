from students.services import average_attendance, average_behavior, calculate_cgpa, detect_trend

from .models import Prediction


def internship_score(student):
    return min(student.internships.count() * 25, 100)


def certification_score(student):
    scores = list(student.certifications.values_list("score", flat=True))
    if not scores:
        return 0
    return round(sum(scores) / len(scores), 2)


def classify_score(score):
    if score >= 40:
        return "Excellent"
    if score >= 30:
        return "Good"
    if score >= 20:
        return "Average"
    return "High Risk"


def generate_suggestion(cgpa, attendance, behavior, internship, certification, trend):
    suggestions = []
    if cgpa < 6:
        suggestions.append("Prioritize remedial academic support and weekly mentoring.")
    elif cgpa < 7.5:
        suggestions.append("Focus on subject-wise revision to lift GPA consistency.")
    else:
        suggestions.append("Maintain current study rhythm and aim for research or project leadership.")
    if attendance < 75:
        suggestions.append("Improve attendance immediately to avoid academic compliance issues.")
    if behavior < 6:
        suggestions.append("Schedule mentoring to strengthen classroom engagement.")
    if internship < 50:
        suggestions.append("Pursue an internship to build stronger industry readiness.")
    if certification < 50:
        suggestions.append("Add at least one relevant certification to strengthen profile depth.")
    if trend == "Decreasing":
        suggestions.append("Recent performance is slipping, so review study habits and workload balance.")
    return " ".join(suggestions)


def compute_prediction(student):
    cgpa = calculate_cgpa(student)
    attendance = average_attendance(student)
    behavior = average_behavior(student)
    internship = internship_score(student)
    certification = certification_score(student)
    score = round(
        (cgpa * 0.4)
        + (attendance * 0.2)
        + (behavior * 0.1)
        + (internship * 0.15)
        + (certification * 0.15),
        2,
    )
    trend = detect_trend(student)
    return {
        "score": score,
        "risk_level": classify_score(score),
        "suggestion": generate_suggestion(cgpa, attendance, behavior, internship, certification, trend),
        "trend": trend,
    }


def get_or_create_prediction(student):
    payload = compute_prediction(student)
    prediction, _ = Prediction.objects.update_or_create(student=student, defaults=payload)
    return prediction
