def clean_database(record_ids):
# Requirement: Remove all odd numbers from the list
    for record_id in record_ids [:]:
        if record_id % 2 != 0:
            record_ids.remove(record_id)
    return record_ids

# Test Case
data = [1, 3, 4, 6, 7, 9, 10]
cleaned = clean_database(data)
print(f"Final List: {cleaned}")
# EXPECTED: [4, 6, 10]
# ACTUAL: [3, 4, 6, 9, 10]