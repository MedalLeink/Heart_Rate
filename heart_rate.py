"""
When you physically exercise to strengthen your heart, you
should maintain your heart rate within a range for at least 20
minutes. To find that range, subtract your age from 220. This
difference is your maximum heart rate per minute. Your heart
simply will not beat faster than this maximum (220 - age).
When exercising to strengthen your heart, you should keep your
heart rate between 65% and 85% of your heart’s maximum rate.
"""

individual_age = int(input("Please enter your age: "))
heart_range_value = 220

max_heartrate_per_minute = heart_range_value - individual_age

slowest = max_heartrate_per_minute * 0.65
fastest = max_heartrate_per_minute * 0.85

print(f"When exercising to strengthen your heart, you should keep your heart rate between {slowest:.0f} and {fastest:.0f} beats per minute.")