print("Thomas Whalen")

'''
Statistical Values:
When given a data set, you can perform various calculations on that data set to find certain values that further
further describe the set. Some of these basic values are listed below:

Maximum - The greatest value of a data set
Minimum - The smallest value of a data set
Average (Mean) - The average value of the data found be summing all the data and dividing that sum by the amount of data
                    values
Range - The difference between the maximum and minimum vales

Create a program that allows the user to repeatedly enter numbers until they enter -999. Once they enter -999, output
the maximum, minimum, average, and range of the numbers entered (besides -999).
You may assume the user will never enter a number smaller than -1000000 or larger than 1000000.
Sample Run:
Enter a number: 5
Enter a number: -3
Enter a number: 11.5
Enter a number: 0
Enter a number: -23
Enter a number: -999
Maximum: 11.5
Minimum: -23.0
Average: -1.9
Range: 34.5
'''

numList = [] # Creates a list for entered numbers

while True:
    inputs = input("Enter a number: ")
    try:
        num = float(inputs) # Converts the inputs into a float for decimals
    except ValueError: # Makes sure you can only enter numbers
        print()
        continue

    if num == -999:
        break  # Stops the loop and removes -999 to the list
    else:
        numList.append(num) # Organizes the list of numbers

if len(numList) == 0:
    print("No numbers were entered.")
else:
    maximum = max(numList)
    minimum = min(numList)
    total = sum(numList) # Grabs the total sum of numbers
    count = len(numList) # Counts the amount of numbers
    average = total / count
    value_range = maximum - minimum

    print("Maximum: " + str(maximum))
    print("Minimum: " + str(minimum))
    print("Average: " + str(average))
    print("Range: " + str(value_range))