def explain_prediction(input_data, prediction):

    reading = input_data.get("reading_score", 0)
    writing = input_data.get("writing_score", 0)

    explanation = f"""
    📊 AI Analysis:

    - Reading Score: {reading}
    - Writing Score: {writing}
    - Predicted Math Score: {prediction}

    🧠 Insight:
    Students with higher reading and writing scores tend to perform better in math.

    📈 Reason:
    Linear Regression identified a strong relationship between literacy and math performance.

    💡 Suggestion:
    Improve writing & reading to boost math score further.
    """

    return explanation