# SuperSQA Progress Tracker Exercises - Version History

This document tracks the development history and key features of each workshop version.

## Workshop 01 - Authentication (Current)
**Branch:** `workshop-01-authentication`  
**Date:** October 2024  
**Status:** ✅ Complete

### Learning Objectives
- File I/O operations with JSON
- Function design and implementation
- Basic authentication logic
- Error handling and data validation
- Code organization with helper functions

### Functions Students Build
1. **`is_user_valid(username, password)`**
   - Validates user credentials
   - Returns structured result with user_id
   - Handles file reading errors gracefully

2. **`get_user_data(user_id)`**
   - Retrieves user course progress data
   - Returns formatted progress summary
   - Demonstrates data lookup and formatting

3. **`create_user(username, password, full_name, email)`**
   - Adds new users to the system
   - Generates unique user IDs
   - Handles file writing operations

### Helper Functions
- **`read_authentication_data()`** - Reads user login data
- **`read_course_progress_data()`** - Reads course progress data

### Data Files
- **`users.json`** - User authentication data
- **`user_data.json`** - Course progress tracking data

### Test Cases
- **Positive tests:** Valid credentials and user IDs
- **Negative tests:** Invalid credentials and non-existent users
- **Error handling:** File not found, invalid JSON

### Difficulty Level
- **Beginner-friendly** - Clear documentation and simple code
- **Progressive learning** - Builds from basic file reading to complex functions
- **Real-world connection** - Functions used in Flask application

---

## Planned Future Workshops

### Workshop 02 - Individual User Files
**Branch:** `workshop-02-individual-files`  
**Learning Objectives:**
- File system operations
- Looping through multiple files
- Advanced error handling
- Solving race condition problems

**Functions:**
- Same as Workshop 01, but working with individual user files
- `read_user_file(user_id)` - Read specific user file
- `list_all_users()` - Get list of all user files
- `backup_user_data()` - Create data backups

### Workshop 03 - Password Security
**Branch:** `workshop-03-password-security`  
**Learning Objectives:**
- Password hashing concepts
- Security best practices
- Salt generation
- Hash verification

**Functions:**
- `hash_password(password)` - Create secure password hash
- `verify_password(password, hash)` - Verify password against hash
- `generate_salt()` - Generate random salt
- `update_user_password(user_id, new_password)` - Update password securely

### Workshop 04 - Data Validation
**Branch:** `workshop-04-data-validation`  
**Learning Objectives:**
- Input validation techniques
- Data sanitization
- Error message handling
- Validation rules

**Functions:**
- `validate_email(email)` - Email format validation
- `validate_username(username)` - Username rules validation
- `validate_user_data(user_data)` - Complete user data validation
- `sanitize_input(input_string)` - Clean user input

### Workshop 05 - User Search
**Branch:** `workshop-05-user-search`  
**Learning Objectives:**
- Search algorithms
- String matching
- Filtering data
- Search optimization

**Functions:**
- `search_users_by_name(name)` - Search by full name
- `search_users_by_email(email)` - Search by email
- `search_users_by_course(course_id)` - Find users in specific course
- `advanced_search(criteria)` - Multi-criteria search

---

## Workshop Development Guidelines

### Workshop Structure
Each workshop follows this consistent pattern:
```
workshops/XX-workshop-name/
├── exercise.py          # Student starter file
├── solution.py          # Complete implementation
├── data/               # Sample data files
│   └── *.json         # Data files for the workshop
└── README.md          # Instructions and learning objectives
```

### Documentation Standards
- **Clear learning objectives** - What students will learn
- **Step-by-step instructions** - How to complete the workshop
- **Code examples** - Expected input/output
- **Test cases** - Both positive and negative scenarios
- **Real-world connection** - How it relates to the Flask app

### Difficulty Progression
- **Workshop 01:** Basic file I/O and functions
- **Workshop 02:** File system operations
- **Workshop 03:** Security concepts
- **Workshop 04:** Data validation
- **Workshop 05:** Search and filtering

### Code Quality Standards
- **Beginner-friendly** - Clear variable names, good comments
- **Error handling** - Graceful handling of edge cases
- **Modular design** - Helper functions for reusability
- **Consistent style** - Follow Python best practices

---

## Quick Start Commands

### Switch to Workshop 01
```bash
git checkout workshop-01-authentication
cd workshops/01-authentication
python exercise.py  # Run student version
python solution.py  # Run complete solution
```

### Create New Workshop
```bash
git checkout -b workshop-02-individual-files
mkdir workshops/02-individual-files
# Create workshop files following the pattern
```

### View All Workshops
```bash
git branch -a | grep workshop
```

---

## Integration with Flask App

Each workshop's functions are designed to integrate directly with the Flask application:

- **Workshop 01** → v1.0-basic-auth
- **Workshop 02** → v1.1-individual-files  
- **Workshop 03** → v1.2-password-security
- **Workshop 04** → v1.3-data-validation
- **Workshop 05** → v1.4-user-search

This creates a clear learning path from exercises to real applications!
