# DO NOT CHANGE THIS PART
import os

# Create the original file to rename
with open('old_name.txt', 'w') as f:
    f.write("This is a test file.")

# write a new function to rename files
def rename_file(old, new):
    if type(old) is not str or type(new) is not str:
        print("Error: both old and new names must be strings.")
        return

    try:
        os.rename(old, new)
        print(f"Success: {old} renamed to {new}")
    except Exception as e:
        print(f"Error: {e}")
    
# Testing mechanism - DO NOT CHANGE THIS!
rename_file("old_name.txt", "new_name.txt")






# Create a sample file to work with
# DO NOT CHANGE THIS PART
with open('data.txt', 'w') as f:
    f.write("Line 1\n")
    f.write("Line 2\n")
    f.write("Line 3\n")

# Your task: complete this function
def count_lines_in_file():
    #YOUR CODE HERE!!
  with open('data.txt', 'r') as data:
      count = 0
      for line in data:
          count +=1
      return count

# Testing mechanism - DO NOT CHANGE THIS PART
print(count_lines_in_file())


# DO NOT MODIFY THIS PART
# Create a source file to copy from
with open('source.txt', 'w') as f:
    f.write("This is the content of the source file.")

# Write your function below
def copy_file_content():
    with open('source.txt', 'r') as source:
        content = source.read()
    
    with open('destination.txt', 'w') as dest:        
        dest.write(content)
  
    
# Testing mechanism - DO NOT MODIFY!
copy_file_content()
with open('destination.txt', 'r') as f:
    print(f.read())