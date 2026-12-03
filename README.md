Project Part 4: Database Programmer README
 
In this project we organized the program around 9 main management categories, each representing a different part of our database: Products, Discounts, Staff, Stores, Inventory, Customers, Sales, Rewards, and Transactions. 
Each category has its own functions that handle the operations associated with it. We separated these functions into individual handler files so that each section of the database has its own place for managing its information. 
It is easier to separate them this way because we ultimately call all of these functions in order to make each of them have their own functionality while also being able to call them as if they are classes.
 
When you run startup.py, the program first establishes a connection to MySQL and prepares the database using our startup and seed data scripts. 
After that, the main menu is displayed, allowing the user to use a number to choose which of the nine management categories they want to access. Once a category is selected, the program displays its corresponding menu. 
Each of the main 9 management categories have their own set of operations within them via the scripts where you then again specify via number which operation you'd like to choose under that category. 
The user can select an operation such as creating, updating, deleting, or viewing a record. On our side startup.py uses our dictionary-based operation mapping to determine which handler function should be called.
It then passes the required information to that function, which performs the requested database operation.
 
We also incorporated CRUD operations which allowed us to perform the 4 most important functions to manage the information in our database. 
The importance of these CRUD functions are that we created reusable CRUD functions in crudFactory.py. These functions create the appropriate SQL statements based on the table and information that goes into them. 
The operation handler files then used these functions to execute the database calls. For example, when a user tries to create a product, the product handler uses the insert function from the CRUD factory. 
Then the insert statement is used using the fields provided by the user and executes it via the database cursor. This saved a lot of time writing repeated code and made the project easier to maintain.
 
Ethan contributed to making the CRUD operations (crudFactory & crudParameterBuilder) as well as making all of the text that we see via the popups such as the scripts and the main prompt with the 9 options that we have to choose from. 
He also created all of the files that we use from the helpers and the frontEnd folder. 
Chris and Prince looked into making sure that the syntax of the operations corresponded to our previous work as well as researching different ways to implement the functions and improve the overall organization of the code. 
Alex worked on making the numbers that were inputted by the user correspond to which action would be taken in correspondence with the database. 
Ethan worked on a couple of the operation handlers while Chris, Prince, and Alex worked on the rest of them.
 
