#Every word is the item, the number to the right of the item is the price and the value on the right of the price is the stock
Store = ["apple", 2, 10, "milk", 7, 7, "ciggarette", 70, 10]
secondary_total = 0
total = 0


def startup():
    ascii_art = r'''
+------------------------------------------------------------------------------------------------------+
|       __          _          ______                 _                              __                |
|      / /___  ___ ( )_____   / ____/___  ____ _   __(_)__  ____  ________     _____/ /_____  ________ |
| __  / / __ \/ _ \|// ___/  / /   / __ \/ __ \ | / / / _ \/ __ \/ ___/ _ \   / ___/ __/ __ \/ ___/ _ \|
|/ /_/ / /_/ /  __/ (__  )  / /___/ /_/ / / / / |/ / /  __/ / / / /__/  __/  (__  ) /_/ /_/ / /  /  __/|
|\____/\____/\___/ /____/   \____/\____/_/ /_/|___/_/\___/_/ /_/\___/\___/  /____/\__/\____/_/   \___/ |
+------------------------------------------------------------------------------------------------------+
    '''
    return ascii_art

def commands():
    help = '''
    Commands
    --------------------------------
    discount: Applies the discount of an item of your selection
    nitem: You can save a new item with a price of your choosing
    products: shows you the list of products and there prices
    transaction: A interaction with the customer that keeps track of change and cost
    tover: turnover since the program has been run
    clear: clears the entire database
    '''
    return help

def spacer():
    spacer = r'''
     
--------------------------------
     
    '''
    return spacer

def save(value):
    '''
    A simple way to save an item into the list
    '''
    #This inserts the value at the end of the list
    Store.append(value)

def edit(original_pos, new_value):
    # This changes the value of a item inside a list to the new value.
    Store[original_pos] = new_value
    
def show():
    '''
    This function creates a better way to display the products
    '''
    
    #I starts at 0 and goes till the very end of the list with a stepsize of 3
    for i in range(0, len(Store), 3):
        #The spacer creates format and structure to our code for when we want to display our list 
        print(spacer().strip())
        #The value of I is the name, the value of I + 1 is the price, I + 2 is the amount of stock left
        print(f"> {Store[i]}: Price: {Store[i + 1]} Stock: {Store[i + 2]}")

    print()

def new_item():
    '''
    This function allows the store owner to put new items on for sale
    '''
    # This asks all of the necessary information about the new item
    item = input("What is the name of the item? ")
    price = int(input("What is the cost of the item? "))
    stock = int(input("How much stock do you have?: "))
    
    #Calls the save function for each value
    save(item)
    save(price)
    save(stock)
    print(spacer())

def discount():
    '''
    This function allows the user to put different items on discount
    '''
    # Asks the name of the item
    value = input("What is the name of the item?: ")
    
    #Checks if the value is inside the store list
    if value in Store:
        #gets location of the item 
        pos = Store.index(value) + 1
        #Retrieves the information of the position of the item
        item = Store[pos]
        #Asks the discount amount in decimal form
        discount = float(input("what is the discount in decimal form?: "))
        #Gets the remainder of the discount
        real_discount = 1 - discount
        #Finds the price of the selected item
        price_amount = float(item) * real_discount
        #edits the price value
        edit(pos, price_amount)
    else:
        print("Item not found")
        
    print("Here is the new item list: ")
    show()
    print(startup())
    
def count_items():
    '''
    This allows the ability to count the items and the total amount automatically
    '''
    #allows the value of the total to be in the global scope so other functions can call it
    global total
    total = 0
    x = 'y'
    #creates a infinite loop until the user inputs anything other than y
    while x == "y":
        item = input("Item name: ").lower()
        #Checks if the item's name is in every 3rd value of the list
        if item in [Store[i] for i in range(0, len(Store), 3)]:
            item_pos = Store.index(item)
            #finds the cost of the item
            cost = Store[item_pos + 1]
            #updates the total
            total = total + cost
            #removes one item from the stock value 
            Store[item_pos + 2] = Store[item_pos + 2] - 1
            #asks if the user wants to re run the loop
            x = input("New item?(y/n)").lower()
        else:
            print("Item not found")
    #converts the total to a string
    total = str(total)
    print(show())
    #Shows the total
    print("The Total is: $" + total)

def money_count():
    '''
    This function automatically calculates the change given if needed and if the person gave the right amount
    '''
    #allows the total variable to be pulled from different functions
    global total
    global secondary_total
    #converts the total to a float so that the total can have 50 cents if needed
    total = float(total)
    money = float(0)
    #asks for more money while the money given is not more than or equal to the total
    while money < total:
        money = float(input("How much money is given?: "))
    #checks if the money is more than the total
    if money > total:
        print("Change: " + str(money - total))
    else:
        #sign-off
        secondary_total = secondary_total + total
        print("Transaction complete :D")
        print("Going back to main menu...")

def checkstock():
    for i in range(0, len(Store), 3):
        #The spacer creates format and structure to our code for when we want to display our list 
        print(spacer().strip())
        #The value of I is the name, the value of I + 1 is the price, I + 2 is the amount of stock left
        print(f"> {Store[i]}: Stock: {Store[i + 2]} {'- RESTOCK NEEDED' if Store[i + 2] <= 5 else ' '}")
    

def restock():
    item = input("Name of the item? ")
    stock_amount = input("How much of the item?: ")
    
    stock_pos = Store.index(item) + 2
    
    edit(stock_pos, stock_amount)

def main():
    '''
    This function creates a command prompt to easily access the functions
    '''
    global total
    global secondary_total
    #Creates  infinite loop
    while True:
        #asks the user what they want the code to do
        cmd = input('CMD ("exit" to end) : ').lower().strip()
        if cmd == 'discount':
            discount()
        elif cmd == 'nitem':
            new_item()
        elif cmd == 'products':
            show()
        elif cmd == 'exit':
            print("Exiting program...")
            #breaks out of the loops
            break
        elif cmd == 'transaction':
            count_items()
            money_count()
            total = 0
        elif cmd == 'help':
            print(commands())
        elif cmd == 'cstock':
            checkstock()
        elif cmd == 'rstock':
            restock()
        elif cmd == 'tover':
            print("The turnover is: " + str(secondary_total))
        elif cmd == 'clear':
            if input('Are you sure you want to clear? (y/n): ').lower() == 'y':
                Store.clear
            else:
                print('Clear aborted')
        else:
            print("Invalid command, please try again.")
            print(spacer().strip())

print(startup())
main()