# William Manu
# Project Airline
# 12/10/2024


def openFile():
    # This function ask the user to enter a file name and attempts to open it.
    # If the file can't be opened, it continues to ask until a valid file is provided.
    goodFile = False
    while goodFile == False:
        fname = input("Please enter a file name: ")
        # Begin exception handling
        try:
            # Try to open the file using the name given
            gradsFile = open(fname, 'r')
            # If the name is valid, set Boolean to true to exit loop
            goodFile = True
        except IOError:
            # If the name is not valid - IOError exception is raised
            print("Invalid file name try again ... ")
    return gradsFile

def getData():

    # This function reads data from a file and organizes it into separate lists.
    dataFile = openFile() # opens the file 

    # Lists to store data from the file
    airlineList = [] 
    flightNumList = [] 
    departureTimeList = [] 
    arrivalTimeList = []
    priceList = []
  

    
    for line in dataFile:
        line = line.strip() 
        if line: 
            try:
                airline, flightNum, departureTime, arrivalTime, price = line.split(',') 
                airlineList.append(airline) 
                flightNumList.append(flightNum)
                departureTimeList.append(departureTime)  
                arrivalTimeList.append(arrivalTime)
                priceList.append(int(price.replace('$', '')))
            except IOError:
                
                print("Invalid data: {}".format(line))

                
    dataFile.close() # Close the file
   

    return airlineList,flightNumList, departureTimeList, arrivalTimeList, priceList

def getChoice():
    # This function displays a menu of options to the user and makes sure a valid choice is made.
    print("")
    print("Please choose one of the following options:")
    print("1 -- Find flight information by airline and flight number")
    print("2 -- Find flights shorter than a specified duration")
    print("3 -- Find the cheapest flight by a given airline")
    print("4 -- Find flight departing after a specified time")
    print("5 -- Find the average price of all flights ")
    print("6 -- Write a file with flights sorted by departure time")
    print("7 -- Quit")
    
    validEntry = False
    while not validEntry:
        try:
            choice = int(input("Choice ==> ")) # Read user input
            if 1 <= choice <= 7:
                return choice
                validEntry = True
            else:
                print("Entry must be between 1 and 7")  
        except ValueError:
            print("Entry must be a number")
            
def findSpecFlight(searchingForFlightNum, searchingForAirline, airlineList, flightNumList, departureTimeList, arrivalTimeList, priceList):
    # This function finds specific flights based on airline and flight number.
    
    indexesofSpecFlights = []

    # Loop through all flights to find matches based on airline and flight number
    for i in range(len(airlineList)):
        if searchingForAirline == airlineList[i] and searchingForFlightNum == flightNumList[i]:
            indexesofSpecFlights.append(i)  # Append index of matching flight

    return indexesofSpecFlights
                
                
    


def shorterFlight(maxTime, arrivalTimeList, departureTimeList):
    # This function finds flights with durations shorter than the specified maximum time.
    indexListOfFlights = []
    
    for i in range(len(departureTimeList)):
        departureHours,depMin = departureTimeList[i].split(":")
        
        arrivalHours,arvMin = arrivalTimeList[i].split(":")
        
        total = (int(departureHours) * 60) + int(depMin) # Convert departure time to minutes
        
        total2 = (int(arrivalHours) * 60) + int(arvMin) # Convert arrival time to minutes
        
        flightDur = total2 - total # Calculate flight duration

    
        
        if flightDur < maxTime:
            indexListOfFlights.append(i) # Append index of flights meeting the criteria

    
    return indexListOfFlights




def cheapestFlight(airlineList, priceList, departureTimeList, arrivalTimeList, findCheapest):
    # This function finds the cheapest flight for a given airline.
    cheapest = -1  
    
    for i in range(len(airlineList)):
        
        if airlineList[i] == findCheapest:  # Check airline match
            
            if cheapest == -1 or priceList[i] < priceList[cheapest]:   # Update cheapest index
                
                cheapest = i

    return cheapest


def findAveragePrice(priceList):
    # This function calculates the average price of all flights.
    total=0

    for i in range (len(priceList)):
        
        total= total + priceList[i] # adds up prices

    averagePrice= total/len(priceList)  # Calculate average

    return averagePrice


def sortflightsbydeparture(airlineList, flightNumList, departureTimeList, arrivalTimeList, priceList):
    # This function sorts flights by departure time and writes the sorted data to a file.

    def time2min(x):
        # Function to convert time to minutes
        # I couldve just used function throughout the whole program but I was to deep in my program by the time I got this work
        hours, minutes = x.split(":")
        return int(hours) * 60 + int(minutes)

    n = len(departureTimeList)
    
    # Set a list of indexes to maintain the original order
    sortedindexes = list(range(n))

    # Sort the indexes based on departure times
    for i in range(n):
        comp = i
        for j in range(i + 1, n):
            if time2min(departureTimeList[sortedindexes[j]]) < time2min(departureTimeList[sortedindexes[comp]]):
                comp = j
        # Swap the indexes
        sortedindexes[i], sortedindexes[comp] = sortedindexes[comp], sortedindexes[i]

    # Define the output file name
    outName = "time-sorted-flights.csv"
    
    # Write the sorted flight data to the output file
    with open(outName, 'w') as outFile:
        for i in sortedindexes:
            outFile.write(
                airlineList[i] + ',' +
                flightNumList[i] + ',' +
                departureTimeList[i] + ',' +
                arrivalTimeList[i] + ',' +
                '$' + str(priceList[i]) + '\n'
            )

    return outName


        

def flightsDepartingAfterTime(specifiedTime, airlineList, flightNumList, departureTimeList, arrivalTimeList, priceList):

    
    specifiedHours, specifiedMin = specifiedTime.split(":")     # Split the specified time into hours and minutes

    
    total = int(specifiedHours) * 60 + int(specifiedMin)    # Convert the specified time into total minutes

    
    indexOfFlightsAfterSpecTime = []# List to store indexes of flights departing after the specified time

    
    # Iterate over the departureTimeList to find flights
    for i in range(len(departureTimeList)):
        
        departureHours, DepartureMin = departureTimeList[i].split(":") # Split the departure time of the current flight into hours and minutes
        
        # Convert the departure time into total minutes
        total2 = int(departureHours) * 60 + int(DepartureMin)
        
        # Check if the departure time is greater than or equal to the specified time
        if total2 >= total:
            indexOfFlightsAfterSpecTime.append(i)  # Add the index to the list
    
    return indexOfFlightsAfterSpecTime# Return the list of indexes for flights departing after the specified time


def printFlight(i, airlineList, flightNumList, departureTimeList, arrivalTimeList, priceList):
    # This function prints details of a single flight.
    print("AIRLINE".ljust(8), "FLT#".ljust(6), "DEPART".rjust(7), "ARRIVE".rjust(7),"PRICE".ljust(5))
    
    print(airlineList[i].ljust(8), str(flightNumList[i].ljust(6)), departureTimeList[i].rjust(7),arrivalTimeList[i].rjust(7),"$",str(priceList[i]).rjust(3))


def printFlights(list1,airlineList, flightNumList, departureTimeList, arrivalTimeList, priceList):
#  This function prints details of multiple flights.
    print("AIRLINE".ljust(8), "FLT#".ljust(6), "DEPART".rjust(7), "ARRIVE".rjust(7),"PRICE".ljust(5))
    
    for j in list1:
        
        print(airlineList[j].ljust(8), flightNumList[j].ljust(6), departureTimeList[j].rjust(7),arrivalTimeList[j].rjust(7),"$",str(priceList[j]).rjust(3))
            

def main():    
    airlineList, flightNumList, departureTimeList, arrivalTimeList, priceList = getData()
    choice = getChoice()

     # Continue until the user chooses to quit
    while choice != 7:
        if choice == 1:
            # Option 1: Find flight by airline and flight number
            airlineName = False  # Sets airlineName to false
            
            while not airlineName:
                print("")  # Print a blank line for better formatting
                searchingForAirline = input("Enter airline name: ")  # Ask user to enter the airline name
                
                if searchingForAirline in airlineList:  # Check if the entered airline exists in the airline list
                    airlineName = True  # Sets airlineName to false
                else:
                    print("")  # Print a blank line for better formatting
                    print("Invalid input -- try again")  # Tells user of invalid input

            flightNumber = False  # Sets flightNumber to false

            while not flightNumber:
                print("")  # Print a blank line for better formatting
                searchingForFlightNum = input("Enter flight number: ")  # Prompt user to enter the flight number
                
                if searchingForFlightNum in flightNumList:  # Check if the entered flight number exists in the flight list
                    flightNumber = True  # Set flightNumber to True
                else:
                    print("")  # Print a blank line for better formatting
                    print("Invalid input -- try again")  # Tells user of invalid input

            # Find all flights matching the specified airline and flight number
            indexesofSpecFlights = findSpecFlight(searchingForFlightNum, searchingForAirline, airlineList, flightNumList, departureTimeList, arrivalTimeList, priceList)

            if not indexesofSpecFlights:
                # If no matching flights are found, tells the user
                print("")  # Print a blank line for better formatting
                print("No matching flights found.")
            else:
                # If matching flights are found, display them
                print("")  # Print a blank line for better formatting
                print("The flight that meets your criteria is: ")
                print("")  # Print a blank line for better formatting
                printFlights(indexesofSpecFlights, airlineList, flightNumList, departureTimeList, arrivalTimeList, priceList)

            choice = getChoice()
                    


        elif choice == 2:
            # Option 2: Find flights shorter than a specified duration
            validTime = False  # Set validTime false
            while not validTime:
                print("")  # Print a blank line for better formatting
                maxTime = input("Enter maximum duration (in minutes): ")  # Ask the user to enter a duration in minutes
                try:
                    maxTime = int(maxTime)  # Attempt to convert the input to an integer
                    if maxTime > 0:  # Check if the entered duration is positive
                        validTime = True  # Valid duration entered, set validTime to True
                    else:
                        print("Flight duration must be greater than 0")  # Tell user of invalid input
                except ValueError:
                    print("Entry must be a number")  # Tell user if input is not a number

            # Call the shorterFlight function to find flights shorter than the specified duration
            indexListOfFlights = shorterFlight(maxTime, arrivalTimeList, departureTimeList)

            if not indexListOfFlights:
                # If no flights meet the criteria, notify the user
                print("")
                print("No flights meet your criteria")
            else:
                # If flights meet the criteria, display them
                print("The flights that meet your criteria are: ")
                print("")  # Print a blank line for better formatting
                printFlights(indexListOfFlights, airlineList, flightNumList, departureTimeList, arrivalTimeList, priceList)

            
            choice = getChoice()

        elif choice == 3:
            # Option 3: Find the cheapest flight by a given airline
            validAirline = False  # Set validAirline false
            
            while not validAirline:
                
                findCheapest = input("Enter airline name: ")  # Ask the user for an airline name
                
                if findCheapest in airlineList:  # Check if the entered airline name is in the list
                    
                    validAirline = True  # Airline is valid, set validAirline to True
                    
                    # Call the cheapestFlight function to find the index of the cheapest flight for the given airline
                    
                    cheapest = cheapestFlight(airlineList, priceList, departureTimeList, arrivalTimeList, findCheapest)
                    
                    print("The flight that meets your criteria is: ")
                    
                    print("")  # Print a blank line for better formatting
                    
                    # Print details of the cheapest flight using the printFlight function
                    
                    printFlight(cheapest, airlineList, flightNumList, departureTimeList, arrivalTimeList, priceList)
                else:
                    # If the airline name is not found, ask the user to try again
                    print("Invalid input -- try again")
            choice = getChoice()
            

        elif choice == 4:
            # Option 4: Find flights departing after a specified time
            print("")
            specifiedTime = input("Enter earliest departure time:  ")

            def getValidTimeInput(specifiedTime):

                validTime = False
                while not validTime:
                    if len(specifiedTime) == 5 and specifiedTime[2] == ':':
                        try:
                            hour = int(specifiedTime[:2])  # Extract hours
                            minute = int(specifiedTime[3:])  # Extract minutes
                            if 0 <= hour < 24 and 0 <= minute < 60:
                                
                                validTime = True # Mark as valid
                                return specifiedTime  # Return the valid time
                            else:
                                print("")
                                # Time is outside valid range, ask the user to try agai
                                specifiedTime = input("Invalid time - Try again ")
                        except ValueError:
                            print("")
                            specifiedTime = input("Invalid time - Try again ")
                    else:
                        print("")
                        # Handle non-integer values in the time input
                        specifiedTime = input("Invalid time - Try again ")
                return specifiedTime

            
            specifiedTime = getValidTimeInput(specifiedTime)

            indexOfFlightsAfterSpecTime = flightsDepartingAfterTime(specifiedTime, airlineList, flightNumList, departureTimeList, arrivalTimeList, priceList)

            if not indexOfFlightsAfterSpecTime:
                print("")
                print("No flights meet your criteria")
            else:
                print("The flights that meet your criteria are:")
                print("")
                printFlights(indexOfFlightsAfterSpecTime, airlineList, flightNumList, departureTimeList, arrivalTimeList, priceList)

            choice = getChoice()

        elif choice == 5:
            # Option 5: Find the average price of all flights
            averagePrice = findAveragePrice(priceList)
            print("")
            print("The average price is $", round(averagePrice,2))
            choice = getChoice()

        elif choice == 6:
            # Option 6: Write sorted flights to a file
            outName = sortflightsbydeparture(airlineList, flightNumList, departureTimeList, arrivalTimeList, priceList)
            print("")
            print("Sorted data has been written to file: ", outName)
            choice = getChoice()
        
        else:
            print("Entry must be between 1 and 7")
            choice = getChoice()
    
    print("Thank you for flying with us") # End of program
