'''
================================
== Written By: David Williams ==
== Date Written: October 30th ==
== 2025...................... ==
== Purpose: To play battleship==
================================
'''
import random
import pickle
import os

def main():
#Assign the name of the save file
    saveFile = "battleshipSave.pkl"
    sunkShips = set()

#Check if the save file already exists
    if os.path.exists(saveFile):
#Loop the question until there is valid input
        choice = ''
        while choice.upper() not in ('Y', 'N'):
            choice = input("Would you like to continue your previous game? (Y/N)")
            
            if choice.upper() == "Y":
#Open the save file
                with open(saveFile, 'rb') as f:
                    state = pickle.load(f)
#Get the values from the existing save file
                processGrid = state['processGrid']
                visibleGrid = state['visibleGrid']
                missiles = state['missiles']
                hits = state['hits']
                ships = state['ships']
                totalHitsRequired = state['totalHitsRequired']
                shipPositions = state['shipPositions']
                sunkShips = state['sunkShips']


#Delete the previous save
            elif choice.upper() == "N":
                os.remove(saveFile)
                ships = {'Boxer': (2,'B'),
                         'Sugar': (3, 'S'),
                         'Rose': (4, 'R'),
                         'Vine': (4, 'V'),
                         'Green': (5, 'G')
                         }
                missiles = 0
                hits = 0
                totalHitsRequired = sum(length for length, _ in ships.values())
                #Create both grids as 2D lists and place the ships on the grid
                processGrid = createGrid()
                visibleGrid = createGrid()
                shipPositions = placeShips(processGrid, ships)
            else:
                print("Please enter Y or N")
    else:
        ships = {
        'Boxer': (2, 'B'),
        'Sugar': (3, 'S'),
        'Rose': (4, 'R'),
        'Vine': (4, 'V'),
        'Green': (5, 'G')
        }
        missiles = 0
        hits = 0
        totalHitsRequired = sum(length for length, _ in ships.values())
        visibleGrid = createGrid()
        processGrid = createGrid()
        shipPositions = placeShips(processGrid, ships)
    
#Loop the game until all ships are sunk or when the user runs out of turns
    while hits < totalHitsRequired:
#Prompt the user to enter a position to shoot a missile
        displayGrid(visibleGrid)
        validCoords = [row + col for row in rows for col in columns]
        userInput = ''
        while userInput not in validCoords:
            userInput = input("Enter coordinate to fire a missile (A1 to J9 or QQ to quit): ").strip().upper()
            if userInput not in validCoords:
                print("Please enter a coordinate between A1 and J10!")
        
#Save the state of the game when user decides to quit the program
        if userInput == 'QQ':
            state = {
            'processGrid': processGrid,
            'visibleGrid': visibleGrid,
            'missiles': missiles,
            'hits': hits,
            'ships': ships,
            'totalHitsRequired': totalHitsRequired,
            'shipPositions': shipPositions,
            'sunkShips': sunkShips
            }
            with open(saveFile, 'wb') as f:
                pickle.dump(state, f)
            print("Game saved. See you later!")
            return

#Translate the given coordinate
        position = checkCoordinate(userInput)
#If the position is not on the board, already hit, or simply invalid then let the user know
        if position is None:
            print("Invalid coordinate. You must enter a coordinate between A1 and J10.")
        r, c = position
        if visibleGrid[r][c] in ('H', 'M'):
            print("You have already hit this coordinate")
            
        if visibleGrid[r][c] == '.':
            missiles += 1
            
        if processGrid[r][c] != '.':
            visibleGrid[r][c] = 'H'
            hits += 1
            processGrid[r][c] = 'H'
            print("That's a hit!")
            for name, (positions, symbol) in shipPositions.items():
                if all(processGrid[r0][c0] == 'H' for r0, c0 in positions):
                    sunkShips.add(name)
             # Replace 'H' with ship letter in visibleGrid
                    for r0, c0 in positions:
                        visibleGrid[r0][c0] = symbol[0]
                    print(f"You sunk the {name}!")

        else:
            visibleGrid[r][c] = 'M'
            print("That's a miss.")
        print(f"Missiles: {missiles}\nHits: {hits}/{totalHitsRequired}")
    print(f"All ships have sunk! You won in {missiles} tries!")
    
    
    
   
rows =    ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J' ]
columns = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '10']

def checkCoordinate(coord):
#Strip the input down to a less error prone format
    coord = coord.strip().upper()
#Assign the label of each row and column a value
    row = coord[0]
    column = coord[1:]
#Store the coordinates of the different points on the grid
    if row in rows and column in columns:
        return rows.index(row), columns.index(column)
    return None
    
    
def createGrid():
    return [['.' for _ in columns] for _ in rows]
    

def displayGrid(grid):
    print("   " + " ".join(columns))
    for i, row in enumerate(grid):
        print(f"{rows[i]}  " + " ".join(row))
        
    
def placeShips(grid, ships):
    shipPositions = {}
#Initialize the variable placed to allow this block to loop until all ships are placed
    for name, (length, symbol) in ships.items():
        placed = False
        while not placed:
#Randomize the position and direction of each ship
            orientation = random.choice(['H', 'V'])
            if orientation == 'H':
                row = random.randint(0, 9)
                col = random.randint(0, 10 - length)
                coords = [(row, col + i) for i in range(length)]
            else:
                row = random.randint(0, 10 - length)
                col = random.randint(0, 9)
                coords = [(row + i, col) for i in range(length)]
                
#Check for overlap before placing a ship and repick a position if there is any
            overlap = False
            for r, c in coords:
                if grid[r][c] != '.':
                    overlap = True
#Exit the loop if there is an overlap
                    break
            if not overlap:
                for r, c in coords:
                    grid[r][c] = symbol[0]
                shipPositions[name] = (coords, symbol)
                placed = True
    return shipPositions

main()