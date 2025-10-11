def parse_ai_response(text):
    """Separates AI output into summary, key points, and Q&A sections."""
    lower = text.lower()
    try:
        s = lower.index("summary")
        k = lower.index("key points")
        q = lower.index("q&a")
        summary = text[s:k].strip()
        key_points = text[k:q].strip()
        qa = text[q:].strip()
        return summary, key_points, qa
    except ValueError:
        return text, "", ""

