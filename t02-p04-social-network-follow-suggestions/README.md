# Social Network Follow Suggestions

## Description

A Python program that suggests accounts for a user to follow based on the accounts followed by their existing followees.

## Features

- Retrieves the accounts already followed by the user.
- Finds accounts followed by those existing followees.
- Excludes the user from suggestions.
- Excludes accounts the user already follows.
- Counts how many mutual followees recommend each account.

## Logic Used

1. Retrieve the accounts already followed by the user using `get()`. If the user does not exist, use an empty set.
2. Create an empty dictionary named `suggestions` to store recommended accounts and their counts.
3. Iterate through each account the user follows.
4. Retrieve the accounts followed by each of those accounts.
5. Iterate through those accounts and check two conditions:
   - The suggested account must not be the user.
   - The suggested account must not already be in the user's following set.
6. Use `get()` to increase the suggestion count for each eligible account.
7. Print the dictionary containing suggested accounts and their recommendation counts.

## Concepts Used

- Dictionaries
- Sets
- Nested loops
- `get()` method
- Membership operators
- Dictionary updates

## Output

Displays suggested accounts along with their recommendation counts.

## Learning Outcome

Understanding how dictionaries and sets can be used to implement a basic social network recommendation system.
