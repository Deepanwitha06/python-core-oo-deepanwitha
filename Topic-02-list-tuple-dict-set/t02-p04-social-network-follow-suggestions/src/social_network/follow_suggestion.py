"""Program: Social Network Follow Suggestions

Description:
Suggests accounts that a user may want to follow based on
the accounts followed by their existing followees.

Concepts: Dictionary, sets, loops and get()."""

follows = {
    'asha': {'ravi', 'meena', 'kiran'},
    'ravi': {'meena', 'john'},
    'meena': {'john', 'kiran', 'priya'},
    'kiran': {'asha'}
}

user = input("Enter name: ")

def follow_suggestion(follows, user):
    # Get the accounts already followed by the user.
    following = follows.get(user, set())
    suggestions = {}

    # Find accounts followed by the user's followees.
    for follow in following:
        for account in follows.get(follow, set()):
            # Exclude the user and already followed accounts.
            if account != user and account not in following:
                suggestions[account] = suggestions.get(account, 0) + 1

    print(suggestions)

follow_suggestion(follows, user)
