
Guest List Checker Code Explanation:

1. Guests List:
   - Contains the names of people allowed to enter the party.
   - All names are written in lowercase to make matching easier.

2. User Input:
   - Uses input() to ask the user for their name.
   - .strip() removes any extra spaces before or after the name.
   - .lower() converts the entire name to lowercase to avoid case sensitivity issues.

3. Checking the Name:
   - if names in guests: checks if the entered name exists in the list.

4. Printing the Message:
   - If the name exists: prints a welcome message and capitalizes the first letter of the name using .capitalize().
   - If the name does not exist: prints a sorry message in the same format.

5. Example Runs:
   - Input: "RAMY" or " rAmY " → Output: "Good to see you, Ramy \nwelcome to the party"
   - Input: "Ali" → Output: "Sorry, couldn't find the name Ali on our list"

Note:
- This code handles all input variations correctly (uppercase, lowercase, and extra spaces).