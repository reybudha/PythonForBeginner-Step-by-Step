# if __name__ =="__main__" in Python.

# The statement if __name__ == "__main__": is a Python idiom that ensures the indented code block only executes when the script is run directly, not when it is imported as a module. 

# How it works:

# Every Python module has a special built-in variable called __name__.
# When a file is executed directly (e.g., via python script.py), Python sets __name__ to the string "__main__".
# When a file is imported into another script, __name__ is set to the module's filename (without the .py extension). 
# Primary Use Cases:

# Reusability: It allows a file to serve as both a standalone program and a library of functions/classes. Code inside the block (like user input prompts or test cases) runs only when the file is the entry point. 
# Entry Point: It acts as the main entry point for the script, similar to public static void main() in Java or void main() in C++

# def greet():
#     print("Hello!")

# if __name__ == "__main__":
#     greet()  # Runs only if this file is executed directly 

