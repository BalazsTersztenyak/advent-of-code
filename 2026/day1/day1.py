# Read file
with open('input.txt', 'r') as f:
    lines = f.readlines()

# Count appearances of each number
count_dict = {}
for line in lines:
    number = int(line.strip())
    if number in count_dict:
        count_dict[number] += 1
    else:
        count_dict[number] = 1

# Find top 3 most common numbers
top_3 = sorted(count_dict.items(), key=lambda x: x[1], reverse=True)[:3]

# Print the results
print("Top 3 most common numbers:")
for number, count in top_3:
    print(f"Number: {number}, Count: {count}")

# Print the 3 numbers multiplied together
product = 1
for number, count in top_3:
    product *= number

print(f"Product of the top 3 numbers: {product}")
