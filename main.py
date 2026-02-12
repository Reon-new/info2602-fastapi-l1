from fastapi import FastAPI
import json
# importing FastAPI class from fastapi module to create a web application instance
# Import the json module to work with JSON data.


app = FastAPI()                             # The function 'FastAPI()' creates an instance of the FastAPI class, 
                                            # which is the main entry point for creating a FastAPI application.

global data                                 # Create a global variable named "data" to store the data read from the "data.json" file.

# read data from file and store in global variable data
with open('./data.json') as f:              # The open('data.json') reads the data from the file data.json and json.
    data = json.load(f)                     # The json.load(f) function converts the JSON data from the file into a Python dictionary structure 


'''
Graphically speaking this is what the json.load() function looks like:

+------------------+         is sent to a             +------------------+        which converts the data         +--------------------------+        
|   Raw data in    |    ----------------------->      |  Data structure  |        ----------------------->        |  global var "data" now   |
|   "data.json"    |                                  |    converter     |        to a dictionary structure       | containing dictionaries  |
+------------------+                                  +------------------+        and is then stored in the       +--------------------------+  
        
'''

# The function '@app.get()' is a decorator that defines a route for the web application.
# It specifies that when a GET request is made to the specified path, the decorated function should be executed.
# In other words, it maps a URL path to a specific function that handles requests to that path.
# Other HTTP methods like POST, PUT, DELETE can also be used with FastAPI 
# using similar decorators like @app.post(), @app.put(), @app.delete().

#                       Syntax:
#  -->       @app.get('/path')                     # Define a GET route for the specified path
#  -->       def function_name():                  # Define a function to handle requests to that path
#  -->          (Function logic here with return statement)

@app.get('/')                                       # "/" represents the home page of the web application.
def hello_world():
    return 'Hello, World!'                          # return 'Hello World' on the webpage as the response

'''
# Task 3
@app.get('/students')
async def get_students():                 # async is a keyword to use asynchronous programming in python which allows the program to handle other tasks while waiting for I/O operations to complete.      
    return data                           # This means that the function can perform non-blocking operations, improving the performance and responsiveness of the application, especially when dealing with I/O-bound tasks like database queries or network requests.                              
'''

# Task 5
@app.get('/students')                                   # Define a GET route for the path '/students' with an optional query parameter 'pref'                
async def get_students(pref=None):                      # We put None as a default value for the 'pref' parameter to allow it to be optional.
    if pref:
        filtered_students =[]                           # Create an empty list to store the filtered students
        for student in data:                            # Iterate through the list of students
            if student['pref'] == pref:                 # Check if the student's 'pref' matches the provided 'pref' query parameter
                filtered_students.append(student)       # If it matches, add the student to the filtered list
        return filtered_students                        # Return the list of filtered students based on the 'pref' query parameter
    return data                                         # If no 'pref' parameter is provided, return the complete list of students

# Task 4
@app.get('/students/{id}')                     # Define a GET route for the path '/students/{id}' where {id} is a path parameter representing the student ID.
async def get_student_id(id):
    for student in data:                       # iterate through each student in the global variable "data"
        if student['id'] == id:                # check if the student's 'id' matches the provided 'id' from the URL
            return student                     # if a match is found, return the corresponding student dictionary
        
# Excersise 1

@app.get('/stats')
async def get_stats():
    
    stats={}                                            # Initialize a dictionary to count programme & preferences occurrences
    
    for student in data:                                # Iterate through each student in the global variable "data"           
    
        pref = student['pref']                          # Get the student's preference in lowercase
        programme = student['programme']                # Get the student's programme in lowercase
        
 # count occurrences of each preference and programme
        
        if pref in stats:
            stats[pref] += 1                             # Increment the count for this preference
        else:
            stats[pref] = 1                              # Initialize the count for this preference
            
        if programme in stats:
            stats[programme] += 1                        # Increment the count for this programme
        else:
            stats[programme] = 1                        # Initialize the count for this programme
            
    return stats                                        # Return the stats dictionary containing counts of preferences and programmes

# Since one dictionary can hold multiple key-value pairs, 
# we can store both programme and preference counts in the same "stats" dictionary.
# This sorts the counts aplhabetically by the names of preferences and programmes as their keys.

# To show the prefs and programmes as separate categories, we can use distinct dictionaries for each category.
# And add them to a main "stats" dictionary to create a nested dicitonary.


# Excersie 2
@app.get('/add/{a}/{b}')
async def add(a,b):
    result = int(a)+ int(b)                    # Parse the input parameters 'a' and 'b' from strings to integers using the int() function and add them together   
    return f"{a} + {b} = {result}"             # Syntanx for formatted string: f" string {variable} string " 

@app.get('/subtract/{a}/{b}')
async def subtract(a,b):
    result = int(a) - int(b)                   # Parse the input parameters 'a' and 'b' from strings to integers using the int() function and subtract them
    return f"{a} - {b} = {result}"

@app.get('/multiply/{a}/{b}')
async def multiply(a,b):
    result = int(a) * int(b)                   # Parse the input parameters 'a' and 'b' from strings to integers using the int() function and multiply them
    return f"{a} * {b} = {result}"

@app.get('/divide/{a}/{b}')
async def divide(a,b):
    result = int(a) / int(b)                   # Parse the input parameters 'a' and 'b' from strings to integers using the int() function and divide them
    return f"{a} / {b} = {result}"