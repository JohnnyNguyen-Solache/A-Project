# A-Project
A collection of 3 states and 10 cities from each and the best heuristic determined either by speed or cost between each.

## How to run
1. Put all four files in the same folder.
2. Open Gui.py in PyCharm and run it.
3. Pick a start city and a goal city.
4. Pick "Shortest distance" or "Lowest time".
5. Click "Find path".

The box at the bottom lists each road taken, then the total miles and total hours.
Running Class.py by itself just prints every city and road. 

## Who did what
1. William Barfknecht: Gathered the city and road data for the .txt files. Converted the data into the loader format and added roads between each state to make sure A* would work across states. 
2. Johnny Solache: Built the skeleton. Wrote the starting code in Class.py including the data loaders, city class, road class, and started both the graph class and main. Started the ReadMe instructions. 
3. Christian Dahir: Added the A* search to the graph class. Added the extension that lets the user choose the shortest distance or the lowest time. With AI assistance built the Tkinter window in the Gui.py file for picking cities and search type. Finished the ReadMe. 
