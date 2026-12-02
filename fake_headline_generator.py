# 1 -import the random module
import random

#2- create subjects

subjects = [
  "Shahrukh khan",
   "Virat Kohli",
    "Nirmala Sitaraman",
    "Narendra Modi",
    "Mamata Banerjee",
    "A group of Monkeys",
    "Prime Minister",
    "Auto Rickshaw Driver from Delhi"
      ]

actions = [
  "launches",
  "cancels",
  "dances with",
  "eats",
  "declares war on",
  "orders",
  "celebrates",
  "Marries"
]

places_or_things = [
  "at Red Fort",
  "in Mumbai Local Train",
  "a plate of samosas",
  "inside parliament",
  "at Ganga Ghat",
  "during IPL Match",
  "at India Gate",
]


# 3 start the headline generations loop

while True:
  subject = random.choice(subjects)

  action = random.choice(actions)

  place_or_things = random.choice(places_or_things)

  headline = f" BREAKING NEWS : {subject} {action} {place_or_things}"

  print("\n" + headline)


  user_input = input("\n Do you want another headline? (yes/no)").strip().lower()

  if user_input == "no":
    break

  #print goodbye message

  print("\n Thanks for using the Fake News Headline Generator. Have a fun day")
