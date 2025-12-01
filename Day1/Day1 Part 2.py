import math
# Read Code.txt into an array, preserving order
with open("Day1/input.txt", "r") as f:
	entries = [line.strip() for line in f if line.strip()]

current_position = 50
print(f"Initial Position: {current_position}")
zero_counter = 0
processed_numbers = 0
full_rounds = 0

for entry in entries:
    modified_entry = entry.replace('L', '-').replace('R', '')
    if int(modified_entry) > 99 or int(modified_entry) < -99:
        if int(modified_entry) < 0:
            num = math.ceil(int(modified_entry) / 100)
        else:
            num = int(modified_entry) // 100
        full_rounds = abs(math.floor(num))
        corrected_entry = int(modified_entry) % 100 if int(modified_entry) > 0 else int(modified_entry) % -100
    else:
        corrected_entry = int(modified_entry)
    new_position = current_position + corrected_entry
    if new_position < 0:
        new_position = 100 - abs(new_position)
        if current_position > 0:
            zero_counter += 1
    elif new_position >= 100:
        new_position = new_position - 100
        zero_counter += 1
    elif new_position == 0:
        zero_counter += 1
    zero_counter += full_rounds
    processed_numbers += 1
    full_rounds = 0
    current_position = new_position
        
print(f"Final Position: {current_position}")
print(f"Zero Counter: {zero_counter}")
print(f"Processed Numbers: {processed_numbers}")