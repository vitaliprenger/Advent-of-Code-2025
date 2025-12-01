# Read Code.txt into an array, preserving order
with open("Day1/input.txt", "r") as f:
	entries = [line.strip() for line in f if line.strip()]

current_position = 50
print(f"Initial Position: {current_position}")
zero_counter = 0
processed_numbers = 0

for entry in entries:
    modified_entry = entry.replace('L', '-').replace('R', '')
    corrected_entry = int(modified_entry) % 100
    current_position = current_position + corrected_entry
    if current_position < 0:
        current_position = 100 - abs(current_position)
    if current_position >= 100:
        current_position = current_position - 100
    if current_position == 0:
        zero_counter += 1
    processed_numbers += 1
        
print(f"Final Position: {current_position}")
print(f"Zero Counter: {zero_counter}")
print(f"Processed Numbers: {processed_numbers}")