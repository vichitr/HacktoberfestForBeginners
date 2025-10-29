# ...new file...
def timeConversion(s: str) -> str:
    """Convert 12-hour time string (hh:mm:ssAM/PM) to 24-hour format."""
    hour = int(s[:2])
    meridian = s[8:]
    # Special-case '12AM' -> 0, '12PM' -> 12 (not 24)
    if hour == 12:
        hour = 0
    if meridian == 'PM':
        hour += 12
    return f"{hour:02d}{s[2:8]}"


if __name__ == "__main__":
    # simple CLI for manual testing
    s = input().strip()
    print(timeConversion(s))
# ...new file...