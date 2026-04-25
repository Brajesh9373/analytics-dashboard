"""Very small SQL safety validator.
Only forbids destructive statements; allows SELECT/CTE/CALL.
"""
import re

FORBIDDEN = re.compile(r"\b(DROP|DELETE|INSERT|UPDATE|CREATE|ALTER|TRUNCATE|EXEC|EXECUTE)\b", re.IGNORECASE)

def validate_sql(sql: str) -> None:
    """Raise ValueError if the SQL contains disallowed keywords.
    This is a lightweight guard – production would use a proper parser.
    """
    if FORBIDDEN.search(sql):
        raise ValueError("SQL contains forbidden statements")
    # Ensure we have at least a SELECT or CALL keyword
    if not re.search(r"\b(SELECT|CALL)\b", sql, re.IGNORECASE):
        raise ValueError("SQL must contain SELECT or CALL statement")
