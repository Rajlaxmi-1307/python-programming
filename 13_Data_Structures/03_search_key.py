# Search a Key in Hash Table

hash_table = {
    "name": "Rahul",
    "age": 22,
    "city": "Pune"
}

# Key to search
search_key = "age"

# Check whether key exists
if search_key in hash_table:
    print("Key found!")
    print("Value:", hash_table[search_key])
else:
    print("Key not found")
