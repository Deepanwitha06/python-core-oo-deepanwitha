follows = { 
'asha':  {'ravi', 'meena', 'kiran'}, 
'ravi':  {'meena', 'john'}, 
'meena': {'john', 'kiran', 'priya'}, 
'kiran': {'asha'}, 
} 

user=input("Enter name: ")

def follow_suggestion(follows,user):
    following=follows.get(user,set())
    suggestions={}

    for follow in following:
        for account in follows.get(follow,set()):
            if account!=user and account not in following:
                suggestions[account]=suggestions.get(account,0)+1

    print(suggestions)

follow_suggestion(follows,user)