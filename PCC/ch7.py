prompt = 'if you tell us who you are, we can personalize the messages you see.'
prompt += '\nwhat is your first name ? '

name = input(prompt)
print(f'hello, {name} !')

age = input('how old are you? ')
#input function only takes in the input data as a string , it can't compare it with another numerical value 
#therefore, we need to convert into numerical values, before we do this 

print(age)
age = int(age)
print(age >= 18)

height = input('how tall are you, in inches? ')
height = int (height)

if height >= 48: 
    print('\nyou are tall enough to ride!')
else: 
    print('\nyou will be able to ride when you are a little older.')

number = input('enter a number, and i will tell you if it is even or odd: ')
number = int(number)

if number % 2 == 0: 
    print(f'the number {number} is even.')
else: 
    print(f'the number {number} is odd.')

current_number = 1
while current_number <= 5: 
    print(current_number)
    current_number+=1

prompt = '\ntell me something, and i will repeat it back to you: '
prompt += '\nenter quit to end the program: '
message = ''

#We define message as an empty string "", so Python has something to check the first time it reaches the while line. 
#if python has nothing to compare, it wont be able to continue running the program, make sure to give message the initial value, even though it's an empty string

active = True
while active: 
    message = input(prompt)

    if message == 'quit':
        active = False
    else: 
        print(message)

#we set the variable active to true, so the program starts in an active state
#doing so makes the while statement simpler because no comparison is made in the while statement itself, the logic is taken care of in other parts of the program

#use break to exit a loop, without running any remaining code in the loop, regardless of the result of any conditional test

prompt = '\n please enter the name of a city you have visted: '
prompt += '\nEnter quit when you are finished.'

while True:
    city = input(prompt)

    if city == 'quit':
        break
    else:
        print(f'i would love to go to {city.title()}')

current_number = 0
while current_number <= 10:
    current_number += 1 
    if current_number % 2 == 0: 
        continue
    #if the current number is even, and % 2 = 0, then we skip the remaining code , print(current_number), only print when the number is odd 

    print(current_number) 


# using a while loop with lists and dictionaries

#1. A for loop is effective for looping through a list
    # but you shouldn't modify a list inside a for loop because Python will have trouble keeping track of the items in the list. 

#2. A while loop is effective for modifying a list as you work through it
    # This allows you to collect, store and organize lots of input to examine and report on later. 
    
#start with users that need to be verified, and an empty ist to hold confirmed users. 
unconfirmed_users = ['alice', 'brian', 'candance']
confirmed_users = []

#verify each user until there are no more unconfirmed users. , move each verified user into the list of confirmed users. 
while unconfirmed_users: 
    current_user = unconfirmed_users.pop()

    print(f'verifying user: {current_user.title()}')
    confirmed_users.append(current_user)

#display all confirmed users. 
print('\nThe following users have been confirmed: ')
for confirmed_user in confirmed_users:
    print(confirmed_user.title())


#remove() to remove a specific value from a list, this worked because the value appeared only once in the list, but what if there are many instances from that list?
#we can still use remove() but put inside a while loop, until no more cat in the list. 

pets = ['dog', 'cat', 'dog', 'goldfish']
while 'cat' in pets:
    pets.remove('cat')

print(pets)

#filling a dictionary with user input
#we try to connect each response with a particular user:

responses = {}

#set a flag to indicate that polling is active. 
polling_active = True

while polling_active:
    #prompt for person' name and response.
    name = input('\nwhat is your name ? ')
    response = input('which mountain would you like to climb someday? ')

    #store the response in the dictionary 
    responses[name] = response

    #find out if anyone else is going to take the poll.
    repeat = input('would you like to let another person respond? (yes/no)')
    if repeat == 'no':
        polling_active = False


#pollling is complete. show the results. 
print('\n poll results')
for name, response in responses.items():
    print(f'{name} would like to climb {response}')