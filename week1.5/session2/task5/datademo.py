# Week 1.5, Session 2: Task 5

# Write a program here to create a Dataset containing data
# from a file named by the user

# Your program should display dataset size, mean and median,
# followed by the individual values (using a for loop)

filename = input("Enter a filename: ")
f = open(filename, "a")
line_input = input("Enter your data, 'STOP' to finish: ")
while line_input.upper() != "STOP":
    f.write(f"{line_input}\n")
    line_input = input("Enter your data, 'STOP' to finish: ")
