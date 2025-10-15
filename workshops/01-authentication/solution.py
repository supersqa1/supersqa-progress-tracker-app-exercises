"""
AUTHENTICATION EXERCISE
======================

In this exercise, you will learn how to:
1. Read data from a JSON file
2. Create functions that validate user credentials
3. Retrieve user data based on user ID
4. Add new users to the system

CHALLENGE:
----------
You need to implement three functions for a user authentication system:

1. is_user_valid(username, password)
   - Takes a username and password as input
   - Reads the users.json file to check if the credentials are valid
   - Returns a dictionary with 'is_valid' (True/False) and 'user_id' (string or None)
   
2. get_user_data(user_id)
   - Takes a user_id as input
   - Returns the user's course progress data from user_data.json
   - Returns a summary of their enrolled courses and progress
   
3. create_user(username, password, full_name, email)
   - Takes user details as input
   - Generates a new user_id (use "user" + next number)
   - Adds the new user to the JSON file
   - Returns the new user_id

EXAMPLE USAGE:
--------------
# Test the functions with these hardcoded values
test_username = "john_doe"
test_password = "password123"
test_user_id = "user001"

# Expected output for is_user_valid:
# {"is_valid": True, "user_id": "user001"}

# Expected output for get_user_data:
# "John Doe - 2 courses enrolled, 52.5% average progress"

# Expected output for create_user:
# "user004" (new user_id)

REQUIREMENTS:
-------------
- Use only basic Python concepts (no advanced libraries)
- Handle file reading/writing errors gracefully
- Use clear, descriptive variable names
- Add comments to explain your logic
- Test your functions with the hardcoded values above

HINTS:
------
- Use json.load() to read JSON files
- Use json.dump() to write JSON files
- Remember to open files with 'r' for reading and 'w' for writing
- Use a for loop to search through the users list
- Generate user_id by counting existing users and adding 1
"""

import json

def read_authentication_data():
    """
    Reads the authentication file (users.json) to get usernames and passwords.
    
    Returns:
        list: List of user dictionaries with login information
    """
    try:
        with open('data/users.json', 'r') as file:
            data = json.load(file)
        return data['users']
    except:
        print("Error: Could not read authentication data")
        return None

def read_course_progress_data():
    """
    Reads the course progress file (user_data.json) to get user progress information.
    
    Returns:
        list: List of user dictionaries with course progress information
    """
    try:
        with open('data/user_data.json', 'r') as file:
            data = json.load(file)
        return data['user_data']
    except:
        print("Error: Could not read course progress data")
        return None

# Hardcoded test values - use these to test your functions
test_username = "john_doe"
test_password = "password123"
test_user_id = "user001"

# Negative test cases - test with invalid credentials
invalid_username = "nonexistent_user"
invalid_password = "wrongpassword"
invalid_user_id = "user999"

def is_user_valid(username, password):
    """
    Validates if the given username and password are correct.
    
    Args:
        username (str): The username to check
        password (str): The password to check
        
    Returns:
        dict: {"is_valid": bool, "user_id": str or None}
    """
    # Read authentication data using helper function
    users = read_authentication_data()
    
    # Check if data was loaded successfully
    if users is None:
        return {"is_valid": False, "user_id": None}
    
    # Loop through each user to find a match
    for user in users:
        # Check if username and password match
        if user['username'] == username and user['password'] == password:
            return {"is_valid": True, "user_id": user['user_id']}
    
    # If no match found, return invalid
    return {"is_valid": False, "user_id": None}

def get_user_data(user_id):
    """
    Gets user course progress data based on user_id.
    
    Args:
        user_id (str): The user ID to look up
        
    Returns:
        str: User progress summary (e.g., "John Doe - 2 courses enrolled, 52.5% average progress")
    """
    # Read course progress data using helper function
    user_data_list = read_course_progress_data()
    
    # Check if data was loaded successfully
    if user_data_list is None:
        return "Error: Could not load user data"
    
    # Loop through each user to find the matching user_id
    for user_data in user_data_list:
        if user_data['user_id'] == user_id:
            # Create a summary of the user's progress
            full_name = user_data['full_name']
            total_courses = user_data['total_courses']
            average_progress = user_data['average_progress']
            
            return full_name + " - " + str(total_courses) + " courses enrolled, " + str(average_progress) + "% average progress"
    
    # If user_id not found, return error message
    return "User not found"

def create_user(username, password, full_name, email):
    """
    Creates a new user and adds them to the JSON file.
    
    Args:
        username (str): The new username
        password (str): The new password
        full_name (str): The user's full name
        email (str): The user's email
        
    Returns:
        str: The new user_id
    """
    # Read existing authentication data using helper function
    users = read_authentication_data()
    
    # Check if data was loaded successfully
    if users is None:
        return None
    
    # Generate new user_id by counting existing users and adding 1
    next_number = len(users) + 1
    new_user_id = "user" + str(next_number).zfill(3)  # Format as user001, user002, etc.
    
    # Create new user dictionary
    new_user = {
        "user_id": new_user_id,
        "username": username,
        "password": password,
        "email": email,
        "full_name": full_name
    }
    
    # Add the new user to the users list
    users.append(new_user)
    
    # Create the complete data structure for writing
    data = {"users": users}
    
    # Write the updated data back to the JSON file
    try:
        with open('data/users.json', 'w') as file:
            json.dump(data, file, indent=2)
        return new_user_id
    except Exception as e:
        print("Error writing to users.json: " + str(e))
        return None

# Test the functions here
if __name__ == "__main__":
    print("Testing authentication functions...")
    print("=" * 40)
    
    # Test is_user_valid with valid credentials
    print("Testing with VALID credentials:")
    result = is_user_valid(test_username, test_password)
    print("is_user_valid result: " + str(result))
    
    # Test is_user_valid with invalid credentials
    print("\nTesting with INVALID credentials:")
    result_invalid = is_user_valid(invalid_username, invalid_password)
    print("is_user_valid result: " + str(result_invalid))
    
    # Test get_user_data with valid user_id
    print("\nTesting get_user_data with VALID user_id:")
    welcome_msg = get_user_data(test_user_id)
    print("get_user_data result: " + welcome_msg)
    
    # Test get_user_data with invalid user_id
    print("\nTesting get_user_data with INVALID user_id:")
    welcome_msg_invalid = get_user_data(invalid_user_id)
    print("get_user_data result: " + welcome_msg_invalid)
    
    # Test create_user
    print("\nTesting create_user:")
    new_user_id = create_user("new_user", "newpass", "New User", "new@example.com")
    print("create_user result: " + str(new_user_id))
