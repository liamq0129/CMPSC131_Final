12/1/2026
    -added loading from file
    issues encountered
        -there weren't any significant bugs, but there was a syntax error from not including parentheses with strip
        -the issue was resolved by adding the parentheses
    -added a message confirming that the transactions in the file were successfully added
12/3/2026
    -added to_line and __str__ to Transaction class
    issues encountered
        -for __str__, I wanted to display the amount with a dollar sign. With negative numbers, the - was after instead of before the $. To resolve this, the string for amount was created separately using an if statement.
    -added category_totals to BudgetTracker class
    issues encountered
        -transactions with the same category have to be added together. If the category has already been added to the dictionary, its value has to be added to, but if it hasnt, the value has to be set. Using .get() with a value of 0, this issue can be solved.
    -added set_budget_limit to BudgetTracker class
12/5/2026
    -added print_category_summary to BudgetTracker class
    issues encountered
        -for the over budget flag, the value for the key in both category_totals() and budget_limits had to be compared. If a budget is not set for a key, a default value of 0 is used.
    -added format_dollars function
        -this function replaced what was in __str__ for the Transaction class (described on 12/3) and was used in print_category_summary.
12/7/2026
    -added find_refund_matches to BudgetTracker class
    issues encountered
        - the list had to be sorted by amount. To do this, the sort method was used with a key function for amount.
        - the refunds had to be found using two pointers. The first starts at the beginning and the second at the end. The pointer with an amount more extreme is incremented, and when the amounts are equal and opposite, the transactions are added to the list as a tuple and both pointers are incremented. There was an issue where equal amounts were treated the same whether they were opposite or not; this was resolved by checking that they are opposite and having breaking the loop otherwise.
12/9/2026
    -added choice 3 (add a new transaction)
    issues encountered
        - the amount needed to be a valid float. To check this, I used try except.
    -added choice 2 (view all transactions)
12/10/2026
    -added monthly matrix
    issues encountered
        - there were some issues with aligning the printed table. I used f strings to format the columns. I needed to set a width of the columns that wouldn't be too short or too long. To get this width, I found the longest category name and added 1. I also made sure to add a minimum width.
12/11/2026
    -added find_transactions_by_date to BudgetTracker class
    issues encountered
        -the list had to first be sorted by date. This had the problem of dates being made up of multiple numbers. I needed to find a way to prioritize years over months and months over days. I considered a few possibilities, and decided to create a helper function the converts a date into a single quantity. This would be by converting each part of the date into days and adding them. That way, they could simply be sorted from low to high.
        -the search function needed to find a list containing all transactions on the date. The recursive binary search function I created could only find one of them. I solved this by checking adjacent transactions in the list until one from a different date was found.
12/12/2026
    -added export_report to BudgetTracker class
    issues encountered
        -The file needed to contain a formatted category summary and monthly matrix. The functions that created these were made to print one line at a time instead of returning a string to print. I don't know of any way to save what would be printed to a file, so I had to modify and rename the functions to instead create strings. I made new functions with the old names that would print the result of the functions to make sure everything still worked.
    -added save_session to BudgetTracker class
    issues encountered
        -The file had to contain two different data types: transactions and budget limits. Because of this, there needed to be some kind of separator so that when the file is loaded, the two sections could be handled separately. I decided to have this separator be a blank line.
    -added load_session to BudgetTracker class
    issues encountered
        -First, I needed to find the separator line in the file. This was fairly simple; I looped through the lines until I found a blank one (just "\n") and saved the index.
        -I noticed the possibility that someone could already have transactions or budget limits loaded and try to load them again. I didn't want to remove this ability, but I added a confirmation message if this was the case before loading any save files. I also added this change when loading transactions in choice 1.