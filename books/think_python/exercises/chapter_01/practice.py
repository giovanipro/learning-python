
# Exercise 1: How many seconds are there in 42 minutes 42 seconds?

minutes_to_seconds = 42 * 60

print("1 - There are", minutes_to_seconds + 42, "seconds in 42 minutes 42 seconds.")

# Exercise 2:  How many miles are there in 10 kilometers? Hint: there are 1.61 kilometers in a mile.

km_to_mile = 10 / 1.61

print(f"2 - There are {km_to_mile:.2f} miles in 10 kilometers.")

# Exercise 3: If you run a 10 kilometer race in 42 minutes 42 seconds, what is your average pace in seconds per mile?

average_pace = (minutes_to_seconds + 42) / km_to_mile

print(f"3 - My average pace is {round(average_pace)} seconds per mile")

# Exercise 4: What is your average pace in minutes and seconds per mile?

pace_minutes = average_pace // 60
pace_seconds = average_pace % 60

print(f"4 - My average pace is {pace_minutes:.0f} minutes and {round(pace_seconds)} seconds per mile")

# Exercise 5: What is your average speed in miles per hour?

hours_per_mile = (average_pace / 60) / 60
average_speed = 1 / hours_per_mile

print(f"5 - My average speed is {average_speed:.2f} miles per hour.")