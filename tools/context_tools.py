"""
Controlled context tools – no internal architecture exposed.
"""

MAX_TOPIC_LENGTH = 100

def validate_input(topic: str) -> bool:
    """Basic input validation."""
    if not topic or len(topic) > MAX_TOPIC_LENGTH:
        return False
    # Reject control characters or obvious injection attempts
    if any(ord(c) < 32 for c in topic):
        return False
    return True

def get_context_summary(topic: str) -> str:
    """
    Returns a safe, high-level summary.
    In a real engagement this would pull from a scoped, permissioned source.
    """
    return (
        f"Context summary for '{topic}':\n"
        "- Scope limited to the requested topic\n"
        "- No raw logs, credentials, or internal system details included\n"
        "- Ready for further controlled queries"
    )
