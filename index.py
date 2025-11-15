# Sample dictionary
test_dict = {
    'a': 100,
    'b': 200,
    'c': 100,
    'd': 300,
    'e': 100
}

# Value to check frequency of
target_value = 100

# Count frequency
frequency = list(test_dict.values()).count(target_value)

# Output result
print(f"The value {target_value} appears {frequency} times in the dictionary.")