# data types in Python
from pyscript import display


first_name = 'Skyler' # String
last_name = 'White' # String
age = 15 # Integer
weight = 45.6 # Float
is_new_student = False # Boolean
sections = ['Emerald', 'Ruby', 'Sapphire', 'Topaz'] # List


display(f'My name is {first_name} {last_name}', target='div1')
display(f'I am a student from 10-{sections[3]}')
