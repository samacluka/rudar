from datetime import datetime
import calendar

def validate_date(date_value):
    """
    Validate if a date is valid for MySQL DATETIME column.
    Returns (is_valid, error_message) tuple.
    """
    if date_value is None:
        return True, None
    
    try:
        if isinstance(date_value, str):
            date_value = datetime.strptime(date_value, "%Y-%m-%d")
        
        if not isinstance(date_value, datetime):
            return False, "Value must be a datetime object or valid date string"
        
        # MySQL DATETIME valid range: '1000-01-01 00:00:00' to '9999-12-31 23:59:59'
        if not (1000 <= date_value.year <= 9999):
            return False, f"Year {date_value.year} is outside MySQL DATETIME range (1000-9999)"
        
        if not (1 <= date_value.month <= 12):
            return False, f"Month {date_value.month} is invalid"
        
        _, last_day = calendar.monthrange(date_value.year, date_value.month)
        if not (1 <= date_value.day <= last_day):
            return False, f"Day {date_value.day} is invalid for month {date_value.month}"
        
        return True, None
        
    except ValueError as e:
        return False, f"Invalid date format or value: {str(e)}"