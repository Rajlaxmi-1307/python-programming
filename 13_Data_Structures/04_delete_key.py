# Delete a Key from Hash Table

hash_table = {
    1: "Apple",
    2: "Banana",
    3: "Orange"
}

# Key to delete
key = 2

# Check whether key exists
if key in hash_table:
    del hash_table[key]
    print("Key deleted successfully")
else:
    print("Key not found")

# Display updated hash table
print("Updated Hash Table:", hash_table)
