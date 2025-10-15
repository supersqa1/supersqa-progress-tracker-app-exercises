# Workshop 01: User Authentication

## Overview
This workshop introduces students to file I/O operations, JSON data handling, and basic authentication logic. Students will build three core functions that form the foundation of a user authentication system.

## Learning Objectives
- Read and write JSON files
- Implement user validation logic
- Handle file operations and errors
- Create functions that work with structured data
- Understand basic authentication concepts

## Files in This Workshop
- `exercise.py` - Starter file with function skeletons for students to complete
- `solution.py` - Complete working implementation for reference
- `data/users.json` - Sample user data file
- `README.md` - This instruction file

## Prerequisites
- Basic Python knowledge (variables, functions, loops, conditionals)
- Understanding of dictionaries and lists
- Familiarity with file paths

## Workshop Structure

### Part 1: User Validation (30 minutes)
Students implement `is_user_valid()` function that:
- Reads user data from JSON file
- Checks username/password combination
- Returns validation result with user ID

### Part 2: User Data Retrieval (20 minutes)
Students implement `get_user_data()` function that:
- Takes a user ID as input
- Returns personalized welcome message
- Handles user not found cases

### Part 3: User Creation (25 minutes)
Students implement `create_user()` function that:
- Generates unique user IDs
- Adds new users to JSON file
- Handles file writing operations

### Part 4: Testing & Integration (15 minutes)
Students test all functions with provided test cases and discuss how these functions would be used in a real Flask application.

## Key Concepts Covered
- **File I/O**: Reading and writing JSON files
- **Error Handling**: Graceful handling of file errors
- **Data Structures**: Working with lists and dictionaries
- **Function Design**: Creating reusable, well-documented functions
- **Authentication Logic**: Basic credential validation

## Real-World Connection
These functions form the core of the authentication system in the main Flask application. Students will see how their standalone functions become part of a larger web application.

## Common Challenges
- **File Path Issues**: Students may struggle with relative vs absolute paths
- **JSON Structure**: Understanding nested data access
- **Error Handling**: Remembering to handle file not found errors
- **User ID Generation**: Creating unique identifiers

## Extension Ideas
- Add password hashing for security
- Implement user deletion functionality
- Add data validation for new users
- Create a simple CLI interface for testing
