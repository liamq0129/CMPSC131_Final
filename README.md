FinTrack is a personal finance application. Running the python file, solution_final.py, a menu will be output in the terminal. The user can choose from 12 choices by entering the corresponding number:  
1. Load transactions from file  
    -The user can input the name of a file (eg transactions.txt) containing transaction data. This is in the format MM/DD/YYYY,description,category,amount. Each line represents a different transaction. If there is already transaction data loaded, the user will be warned that that data will not be deleted (the data from the file will be added on top of it). It will prompt the user whether they want to continue, with Y meaning continue and N meaning don't.  
2. View all transactions  
    -This will output every transaction loaded in a readable format  
3. Add a new transaction  
    -This will prompt users to enter the date (MM/DD/YYYY), description, category, and amount (eg 100.00 or 50, not $100) of a new transaction. It will be added to the list. The program will reprompt the user if the input for amount is not a number.  
4. Category summary  
    -This will output the total amount spent/gained for each category. If the user has set a budget limit (see choice 6), it will also display whether the amount is over the budget.  
5. Monthly spending matrix  
    -This will output the amount spent/gained in each category for each month as an aligned table.
6. Set a budget limit  
    -The user will be prompted for a category along with the budget limit they would like to add. This can be used with the category summary to see in which categories the user has gone over budget.
7. Find refund/purchase matches  
    -This will search through all transactions to find refund/purchase pairs (two transactions where the amount sums to zero). These will be displayed to the user.
8. Search for a transaction by date  
    -This will prompt the user for a date (MM/DD/YYYY). It will search for and display all transactions on that date.
9. Export a report to file  
    -This will prompt the user for a file name. A readable category summary and monthly matrix will be written to the file. The file should be a .txt
10. Save session  
    -This will save transactions and budget limits to a save file. The transactions are listed first in the format MM/DD/YYYY,description,category,amount. Each transaction is a separate line. An empty line is added afterwards to separate it from the budget limits. The budget limits are in the format category:amount. Each budget limit is on a separate line. The blank separator must be added after the transactions / before the budget limits even if only one of the two are in the save file. The program will do this formatting automatically when the user chooses to save their session. The user is prompted for the name of the file they want to save to.
11. Load session  
    -This will load the transaction and budget limit data from a user-specified save file. The data will be added onto whatever is already loaded. This uses the same warning described in choice 1 if there are already transactions or budget limits loaded. See choice 12 to clear loaded data.
12. Quit  
    -Quits the program. Any data that was not saved will be lost. The program can be started again by running the python file.
