# Creating an array 
num_list = [1, 3, 4, 5, 6, 7, 8, 9, 10]

# Print the array elements
print("Original array:", num_list)

# Taking input for the element to insert
user_element = int(input("Enter element to insert in array: "))

# Taking input for the position to insert at (1-based index for user clarity)
user_position = int(input("Enter position (1 to {}): ".format(len(num_list) + 1)))

# Check if user inputs are valid
if user_position < 1 or user_position > len(num_list) + 1:
    print(f"Invalid position! Please enter between 1 and {len(num_list) + 1}.")
else:
    # Manual insertion logic (without using insert())
    num_list.append(0)  # Make space for new element
    i = len(num_list) - 1

    # Shift elements to the right
    while i > user_position - 1:
        num_list[i] = num_list[i - 1]
        i -= 1

    # Insert new element at correct position
    num_list[user_position - 1] = user_element

    print("Array after manual insertion:", num_list)

# -------------------------
# Using Python's built-in insert() method
# -------------------------
# Reset array for demo
num_list = [1, 3, 4, 5, 6, 7, 8, 9, 10]

# Insert element using built-in function
user_element = int(input("\nEnter element to insert in array (built-in insert): "))
user_position = int(input("Enter position (1 to {}): ".format(len(num_list) + 1)))

if user_position < 1 or user_position > len(num_list) + 1:
    print(f"Invalid position! Please enter between 1 and {len(num_list) + 1}.")
else:
    num_list.insert(user_position - 1, user_element)
    print("Array after using insert() method:", num_list)