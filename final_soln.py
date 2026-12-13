"""
FinTrack — Personal Budget & Expense Tracker
CMPSC 131 Final Project — Starter Code

Fill in the TODOs. Do not import the csv module — parse lines yourself
with string methods, per the spec.
"""

MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

class Transaction:
    """Represents a single financial transaction."""

    def __init__(self, date: str, description: str, category: str, amount: float):
        self.date = date                # "MM/DD/YYYY"
        self.description = description
        self.category = category
        self.amount = amount

    def to_line(self) -> str:
        """Return this transaction formatted back into a data-file line."""
        # TODO: return a comma-separated string: date,description,category,amount
        return f"{self.date},{self.description},{self.category},{self.amount}"

    def __str__(self) -> str:
        # TODO: return a nicely formatted, human-readable one-line summary
        amountStr = format_dollars(self.amount)
        return f"Date: {self.date}, Description: {self.description}, Category: {self.category}, Amount: {amountStr}"

class BudgetTracker:
    """Holds all transactions and budget limits, and performs analysis."""

    def __init__(self):
        self.transactions = []      # list of Transaction objects
        self.budget_limits = {}     # category (str) -> monthly limit (float)

    # ---------- Loading data ----------

    def load_from_file(self, filename: str) -> None:
        """Parse a comma-separated transaction file into Transaction objects."""
        # - open the file with a `with` statement
        with open(filename,"r") as file:
            transactions_list = file.readlines()
        # - for each line: strip it, split on ",", build a Transaction
            count = 0
            for line in transactions_list:
                line = line.strip().split(",")
                date = line[0]
                description = line[1]
                category = line[2]
                amount = float(line[3])
            # - append it to self.transactions
                self.add_transaction(date,description,category,amount)
                count+=1
            print(f"Successfully added {count} transactions")

    def add_transaction(self, date: str, description: str, category: str, amount: float) -> None:
        """Create and store a new Transaction."""
        transact = Transaction(date,description,category,amount)
        self.transactions.append(transact)

    # ---------- Category summary (dictionaries) ----------

    def category_totals(self) -> dict:
        """Return a dict of category -> total amount spent (negative = expense)."""
        dict = {}
        for transact in self.transactions:
            cat = transact.category
            amt = transact.amount
            dict[cat] = dict.get(cat,0)+amt
        return dict

    def set_budget_limit(self, category: str, limit: float) -> None:
        """Set/update the monthly budget limit for a category."""
        self.budget_limits[category] = limit

    def print_category_summary(self) -> None:
        print(self.category_summary_string())

    def category_summary_string(self) -> str:
        """Print each category's total and flag categories over budget."""
        # TODO: use category_totals() and self.budget_limits
        dict = self.category_totals()
        out = ""
        for key in dict:
            flag = ""
            tot = -dict.get(key)
            limit = self.budget_limits.get(key,-1) #-1 if no budget set
            if tot > limit and limit != -1:
                flag = " *** OVER BUDGET ***"
            out+=f"{key}: {format_dollars(dict.get(key))}{flag}\n"
        return out

    # ---------- Monthly matrix (2D lists) ----------

    def build_monthly_matrix(self) -> tuple:
        """
        Build a 2D list: rows = sorted unique categories, columns = months 1-12.
        Returns (categories_list, matrix) where matrix[i][j] is the total
        for categories_list[i] in month j+1.
        """
        # TODO
        categories_list = []
        matrix = []
        for transact in self.transactions:
            cat = transact.category
            amt = transact.amount
            month = int(transact.date[:2])
            loc = 0
            if not cat in categories_list:
                categories_list.append(transact.category)
                matrix.append([0]*12)
                loc = len(categories_list)-1
            else:
                for c in range(len(categories_list)):
                    if categories_list[c] == cat:
                        loc = c
                        break
            matrix[loc][month-1]+=amt
        return (categories_list,matrix)
            
    def print_monthly_matrix(self) -> None:
        print(self.monthly_matrix_string())

    def monthly_matrix_string(self) -> str:
        """Print the monthly matrix as an aligned table with month headers."""
        # TODO
        matrix = self.build_monthly_matrix()
        list = matrix[0]
        matrix = matrix[1]

        #width of columns
        l = 0
        min = 9
        for i in list:
            if len(i) > l:
                l = len(i)
        l+=1
        if l < min:
            l = min

        string = " "*(l+1)
        for m in MONTHS:
            string+=f"{m:<{l}}"
        string+="\n"
        for i in range(len(matrix)):
            string+=f"{list[i]:<{l}}"
            for j in matrix[i]:
                j = format_dollars(j)
                if j[0] == "$": #offsets - by 1 space to the left so $ are in line
                    j=" "+j
                string+=f"{j:<{l}}"
            string+="\n"
        return string
        

        

    # ---------- Two-pointer refund matching ----------

    def sort_helper(self, transaction):
        return transaction.amount

    def find_refund_matches(self) -> list:
        """
        Sort a COPY of self.transactions by amount, then use the two-pointer
        technique (one pointer at each end of the sorted list) to find pairs
        whose amounts sum to approximately 0 (a purchase and its refund).

        Do NOT use a nested loop / brute-force all-pairs search here.
        Return a list of (Transaction, Transaction) tuples.
        """
        lst = self.transactions[:]
        lst.sort(key=self.sort_helper)
        low = 0
        high = len(lst)-1
        out = []
        while high > low:
            low_amt = lst[low].amount
            high_amt = lst[high].amount
            if abs(low_amt) > abs(high_amt):
                low+=1
            elif abs(low_amt) < abs(high_amt):
                high-=1
            elif low_amt == -high_amt:
                out.append((lst[low],lst[high]))
                low+=1
                high-=1
            else:
                break
        return out

    # ---------- Recursive binary search by date ----------

    def date_to_day(self,date):
        MONTH_LENGTHS = [31,28,31,30,31,30,31,31,30,31,30,31]
        month = int(date[0:2])
        day = int(date[3:5])
        year = int(date[6:])
        total = (year-1)*365
        for m in range(month-1):
            total += MONTH_LENGTHS[m]
        total += day
        if day == 29 and month == 1:
            total -= 0.5 #leap days are treated as half days
        return total
    
    def transact_to_day(self, transact):
        return self.date_to_day(transact.date)

    def find_date(self, lst, target, low, high):
        if low > high:
            return -1 #target not in list
        mid = low+(high-low)//2
        val = self.transact_to_day(lst[mid])
        if val == target:
            return mid
        elif val > target:
            return self.find_date(lst,target,low,mid-1)
        else:
            return self.find_date(lst,target,mid+1,high)
        
    def get_bounds(self, lst, pos):
        lower = pos
        upper = pos
        date = self.transact_to_day(lst[pos])
        while self.transact_to_day(lst[lower]) == date and lower >=0:
            lower-=1
        lower+=1
        while self.transact_to_day(lst[upper]) == date and upper < len(lst):
            upper+=1
        upper-=1
        return (lower,upper)
        

    def find_transactions_by_date(self, target_date: str) -> list:
        """
        Sort a COPY of self.transactions by date, then use a recursive
        binary search to locate transactions on target_date.
        Return a list of matching Transaction objects (there may be more
        than one on the same date).
        """
        # TODO: likely needs a recursive helper function/method that takes
        # the sorted list and a (low, high) range
        lst = self.transactions[:]
        lst.sort(key=self.transact_to_day)
        target = self.date_to_day(target_date)
        pos = self.find_date(lst,target,0,len(lst)-1)
        bounds = self.get_bounds(lst,pos)

        res = []
        for i in range(bounds[0],bounds[1]+1):
            res.append(lst[i])

        return res
        
        
        
        

    # ---------- Export / save / load ----------

    def export_report(self, filename: str) -> None:
        """Write the category summary and monthly matrix to a text file."""
        summary_string = self.category_summary_string()
        matrix_string = self.monthly_matrix_string()
        with open(filename, "w") as f:
            f.write("Category Summary:\n")
            f.write(summary_string+"\n")
            f.write("Monthly Matrix:\n")
            f.write(matrix_string)

    def save_session(self, filename: str) -> None:
        """Write all transactions and budget limits to a save file."""
        # TODO: pick a simple line-based format; document it in your README
        with open(filename, "w") as f:
            for transact in self.transactions:
                f.write(f"{transact.to_line()}\n")
            f.write("\n")
            for key in self.budget_limits:
                f.write(f"{key}:{self.budget_limits[key]}\n")

                

    def load_session(self, filename: str) -> None:
        """Load transactions and budget limits from a save file."""
        with open(filename, "r") as f:
            everything = f.readlines()
        index=-1
        for i in range(len(everything)):
            if everything[i] == "\n":
                index = i
                break
        if index == -1: #no separator found = bad save file
            print("Error: File does not contain separator line")
        transact_list = everything[0:index]
        budgets_list = everything[index+1:]
        for line in transact_list:
            line = line.strip().split(",")
            date = line[0]
            description = line[1]
            category = line[2]
            amount = float(line[3])
            self.add_transaction(date,description,category,amount)
        for line in budgets_list:
            line = line.strip().split(":")
            key = line[0]
            val = float(line[1])
            self.budget_limits[key] = val

            

def format_dollars(amount: float) -> str: #formats a dollar amount as a string"
    amount = round(amount,2)
    amountStr = "$"+str(amount)
    if amount < 0:
        amountStr = "-$"+str(amount*-1)
    return amountStr

def is_float(val):
    try:
        float(val)
        return True
    except:
        return False

def get_valid_amount(prompt: str) -> float:
    """Repeatedly prompt until the user enters a valid float (indefinite loop)."""
    # TODO
    amount = input(prompt)
    while not is_float(amount):
        print("Invalid Input")
        amount = input(prompt)
    return float(amount)

def main() -> None:
    tracker = BudgetTracker()

    while True:
        print("\n===== FinTrack Menu =====")
        print("1. Load transactions from file")
        print("2. View all transactions")
        print("3. Add a new transaction")
        print("4. Category summary")
        print("5. Monthly spending matrix")
        print("6. Set a budget limit")
        print("7. Find refund/purchase matches")
        print("8. Search for a transaction by date")
        print("9. Export report to file")
        print("10. Save session")
        print("11. Load session")
        print("12. Quit")

        choice = input("Choose an option: ").strip()

        # TODO: dispatch to the right method based on `choice`
        if choice == "12":
            print("Goodbye!")
            break
        elif choice == "1":
            cont = "Y"
            if len(tracker.transactions) > 0:
                print("Transactions are already loaded. These will not be deleted.")
                cont = input("Continue (Y or N)? ").strip()
            if cont == "Y":
                file_name = input("File name: ").strip()
                tracker.load_from_file(file_name)
        elif choice == "2":
            for transaction in tracker.transactions:
                print(transaction)
        elif choice == "3":
            date = input("Date (MM/DD/YYYY): ").strip()
            description = input("Description: ").strip()
            category = input("Category: ").strip()
            amount = get_valid_amount("Amount: ")
            tracker.add_transaction(date,description,category,amount)     
        elif choice == "4":
            tracker.print_category_summary()
        elif choice == "5":
            tracker.print_monthly_matrix()
        elif choice == "6":
            category = input("Category: ").strip()
            limit = get_valid_amount("Limit: ")
            tracker.set_budget_limit(category,limit)
        elif choice == "7":
            lst = tracker.find_refund_matches()
            print("Refunds:")
            for i in lst:
                print(f"{i[0]};\n{i[1]}\n")
        elif choice == "8":
            date = input("Date (MM/DD/YYYY): ").strip()
            lst = tracker.find_transactions_by_date(date)
            for transact in lst:
                print(transact)
        elif choice == "9":
            filename = input("File Name: ").strip()
            tracker.export_report(filename)
        elif choice == "10":
            filename = input("File Name: ").strip()
            tracker.save_session(filename)
        elif choice == "11":
            cont = "Y"
            if len(tracker.transactions) > 0 or len(tracker.budget_limits) > 0:
                if len(tracker.transactions) > 0:
                    print("Transactions are already loaded. These will not be deleted.")
                if len(tracker.budget_limits) > 0:
                    print("Budget limits are already loaded. These will not be deleted.")
                cont = input("Continue (Y or N)? ").strip()
            if cont == "Y":
                filename = input("File Name: ")
                tracker.load_session(filename)
        else:
            print("Invalid")
        


if __name__ == "__main__":
    main()
