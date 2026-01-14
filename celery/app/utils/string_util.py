
def cut_around(base_str: str,
               sub_str: str,
               padding: int = 5,
               trail_len: int = 3,
               trail_char: str = "."):
    try :
        i = base_str.index(sub_str)
    except ValueError:
        return base_str
    
    sub_len = len(sub_str)
    lower = max(i - padding, 0)
    upper = min(i + padding + sub_len, len(base_str))
    le = trail_char * min(lower, trail_len)
    ue = trail_char * min(len(base_str) - upper, trail_len)
    return f"{le}{base_str[lower:upper]}{ue}"