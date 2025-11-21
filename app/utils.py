def simple_predict(data):
    scores = [s for s in [data.math_score, data.reading_score, data.writing_score] if s is not None]

    if not scores:
        base = 50.0
    else:
        base = sum(scores)/len(scores)

    if data.test_preparation_course and data.test_preparation_course.lower() != "none":
        base += 5.0

    return max(0.0, min(100.0, round(base,2)))
