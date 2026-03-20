import zxcvbn

def analyze_password(password: str) -> dict:
    """
    Analyze the given password using zxcvbn.
    Returns a dictionary of results including score, crack time, and feedback.
    """
    results = zxcvbn.zxcvbn(password)
    return {
        'score': results['score'],
        'crack_time_display': results['crack_times_display']['offline_fast_hashing_1e10_per_second'],
        'feedback': results['feedback']
    }
