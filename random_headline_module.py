# import the random module
import random

# 2 create subjectt
subjects = [
     "Sharukh khan",
     "Virat kohli",
     "Nirmala Sitaraman",
     "A Group of Monkey",
     "Prime Ministed Rahul Gandi",
     "Auto Rikshaw Driver from Delhi",
     "death of Amithab bachan"
   
]

actions =[
    "Lanuches",
    "cancles",
    "dancer with",
    "eats",
    "declares war on",
    "orders",
    "celebration",
    "Attact on"
]

Places_or_things =[
   "at red Fort",
   "Mumbai local Train",
   "a plate of Samosa",
   "Insside of Parliment",
   "at Ganga Ghat",
   "During IPL Match",
   "IN orange City",
   " At India Gate"
]

#  strat headline generation loop
while True:
    subject= random.choice(subjects)
    action = random.choice(actions)
    Places_or_thing = random.choice(Places_or_things)

    headline = f"BREKING NEWS: {subject} {action} {Places_or_thing}"

    print("\n" , headline)
    user_input= input("\nDo you want another headline? (yes/no)").strip().lower
    if user_input == "no":
        break

# print goodbye message
print("\nThnaks for using the Fake News Headline Generator. Have a fun day")  