import statistics as stat
# allows us to use the statistics package built into python as the module named stat 

import cleaner

# import module named cleaner which contains the function clean_heartrate_data
# a function named clean_heartrate_data that contains the variable paramater single_line_content inside this function an empty list is created called cleaned_data
# also for all the variables inside single_line_content i'm using e.strip to remove leading and trailing spaces as wel as \n
# also im using if e and e to check for lines that contain empty strings and NO DATA and if the line doesn't contain those things im using append(int(e)) to convert those lines from the file into integers and adding them to the empty list clean_data

import matplotlib.pyplot as matp

# always us to use the matlab packagage in order to get a matlab like interface in order to express our dataset as a visual

with open("data/phase0.txt", "r") as f:
    single_line_content = f.readlines()
    print(single_line_content)
    
    # opening the file data/phase.txt in read mode as the variable f using with before open autocloses this file after reading
    # then I use f.readlines to read the whole file and store each line as a seperate string inside a list called single_line_content here using readlines works cuz small data sample but reading over the data line by line is universally more efficent 

    cleaned_data = cleaner.clean_heartrate_data(single_line_content)
print(cleaned_data)

# assigning a variable called clean_data to the function clean_heartrate_data that contains the variable single_line_content which is where the data is being read from
# now i can call and excute this function will get a list with clean data

print(stat.mean(cleaned_data))
print(stat.median(cleaned_data))
min_val = min(cleaned_data)
max_val = max(cleaned_data)
print(max_val - min_val)

# used the built in stat function imported first to print the mean and median and created two variables and subtracted them in oder to find the range max-min





# def pte_data(data: list) -> tuple:
#     """
#     Clean raw heart-rate data by removing malformed or impossible values.
#     """
#     pass


# def average(data: list) -> float:
#     """
#     Calculate average of a list of integers using a for-loop. Assumes data is clean.
#     """
#     pass


# def median(data: list) -> float:
#     """
#     """
#     pass


# def range(data: list) -> float:
#     """
#     """
#     pass


# def rolling_avg(data: list, k: int) -> float:
#     """
#     CHALLENGE FUNCTION (Optional)
#     """
#     pass


# def run(file: str):
#     """
#     Process heart rate data from the a file by cleaning and
#     calculating summary statistics. Print out final values.

#     Args:
#         filename (str): The path to the data file (e.g., 'data/phase0.txt').

#     Returns:
#         float, float, float: You will return the average, median, and range.
#     """
#     data = []

#     # open file using file I/O and read it into the `data` list
#     ...

#     # Use `clean_heartrate_data` to clean the data and remove invalid entries
#     cleaned_list, removed_values = ...

#     # calculate the average, median, and range of this file using the functions you've wrote
#     ...

#     # print out your data quality measure to the console
#     ...

#     # print out your descriptive statistics to the console
#     ...


# if __name__ == "__main__":
#     run("data/phase0.txt")
#     run("data/phase1.txt")
#     run("data/phase2.txt")
#     run("data/phase3.txt")
    
