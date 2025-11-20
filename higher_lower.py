import random

logo = """
██╗  ██╗██╗ ██████╗ ██╗  ██╗███████╗██████╗     ██╗      ██████╗ ██╗    ██╗███████╗██████╗ 
██║  ██║██║██╔════╝ ██║  ██║██╔════╝██╔══██╗    ██║     ██╔═══██╗██║    ██║██╔════╝██╔══██╗
███████║██║██║  ███╗███████║█████╗  ██████╔╝    ██║     ██║   ██║██║ █╗ ██║█████╗  ██████╔╝
██╔══██║██║██║   ██║██╔══██║██╔══╝  ██╔══██╗    ██║     ██║   ██║██║███╗██║██╔══╝  ██╔══██╗
██║  ██║██║╚██████╔╝██║  ██║███████╗██║  ██║    ███████╗╚██████╔╝╚███╔███╔╝███████╗██║  ██║
╚═╝  ╚═╝╚═╝ ╚═════╝ ╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝    ╚══════╝ ╚═════╝  ╚══╝╚══╝ ╚══════╝╚═╝  ╚═╝
"""

vs = """
██╗   ██╗███████╗
╚██╗ ██╔╝██╔════╝
 ╚████╔╝ ███████╗
  ╚██╔╝  ╚════██║
   ██║   ███████║
   ╚═╝   ╚══════╝
"""
game_over = r"""
 ██████╗  █████╗ ███╗   ███╗███████╗     ██████╗ ██╗   ██╗███████╗██████╗ 
██╔════╝ ██╔══██╗████╗ ████║██╔════╝    ██╔═══██╗██║   ██║██╔════╝██╔══██╗
██║  ███╗███████║██╔████╔██║█████╗      ██║   ██║██║   ██║█████╗  ██████╔╝
██║   ██║██╔══██║██║╚██╔╝██║██╔══╝      ██║   ██║╚██╗ ██╔╝██╔══╝  ██╔══██╗
╚██████╔╝██║  ██║██║ ╚═╝ ██║███████╗    ╚██████╔╝ ╚████╔╝ ███████╗██║  ██║
 ╚═════╝ ╚═╝  ╚═╝╚═╝     ╚═╝╚══════╝     ╚═════╝   ╚═══╝  ╚══════╝╚═╝  ╚═╝
"""


# Data for celebrities (name, description, country, followers)
data = [
    {"name": "Cristiano Ronaldo",
     "followers": 630, 
     "description": "Footballer", 
     "country": "Portugal"},

    {"name": "Taylor Swift",
     "followers": 520, 
     "description": "Singer", 
     "country": "USA"},

    {"name": "Dwayne Johnson",
     "followers": 400, 
     "description": "Actor", 
     "country": "USA"},

    {"name": "Selena Gomez",
     "followers": 420, 
     "description": "Singer and actress", 
     "country": "USA"},

    {"name": "Lionel Messi",
     "followers": 500, 
     "description": "Footballer", 
     "country": "Argentina"},

    {"name": "Kylie Jenner",
     "followers": 400, 
     "description": "Businesswoman", 
     "country": "USA"},

    {"name": "Ariana Grande",
     "followers": 380, 
     "description": "Singer and actress", 
     "country": "USA"},

    {"name": "Kim Kardashian",
     "followers": 360, 
     "description": "Reality star", 
     "country": "USA"},

    {"name": "Neymar Jr",
     "followers": 420, 
     "description": "Footballer", 
     "country": "Brazil"},

    {"name": "Beyoncé",
     "followers": 320, 
     "description": "Singer", 
     "country": "USA"},

    {"name": "Billie Eilish",
     "followers": 300, 
     "description": "Singer", 
     "country": "USA"},

    {"name": "Shakira",
     "followers": 290, 
     "description": "Singer", 
     "country": "Colombia"},

    {"name": "Rihanna",
     "followers": 350, 
     "description": "Singer", 
     "country": "Barbados"},

    {"name": "Zendaya",
     "followers": 310, 
     "description": "Actress", 
     "country": "USA"},

    {"name": "Kendall Jenner",
     "followers": 330, 
     "description": "Model", 
     "country": "USA"},

    {"name": "Eminem",
     "followers": 280, 
     "description": "Rapper", 
     "country": "USA"},

    {"name": "Justin Bieber",
     "followers": 400, 
     "description": "Singer", 
     "country": "Canada"},

    {"name": "Oprah Winfrey",
     "followers": 200, 
     "description": "TV Host", 
     "country": "USA"},

    {"name": "LeBron James",
     "followers": 380, 
     "description": "Basketball Player", 
     "country": "USA"},

    {"name": "David Beckham",
     "followers": 260, 
     "description": "Footballer", 
     "country": "UK"},

    {"name": "Chris Hemsworth",
     "followers": 250, 
     "description": "Actor", 
     "country": "Australia"},

    {"name": "Will Smith",
     "followers": 300, 
     "description": "Actor", 
     "country": "USA"},

    {"name": "Gigi Hadid",
     "followers": 290, 
     "description": "Model", 
     "country": "USA"},

    {"name": "Cardi B",
     "followers": 270, 
     "description": "Rapper", 
     "country": "USA"},

    {"name": "Kourtney Kardashian",
     "followers": 250, 
     "description": "Reality Star", 
     "country": "USA"},

    {"name": "Chris Evans",
     "followers": 240, 
     "description": "Actor", 
     "country": "USA"},

    {"name": "Post Malone",
     "followers": 280, 
     "description": "Rapper", 
     "country": "USA"},

    {"name": "Miley Cyrus",
     "followers": 260, 
     "description": "Singer", 
     "country": "USA"},

    {"name": "Tom Holland",
     "followers": 230, 
     "description": "Actor", 
     "country": "UK"},

    {"name": "Emma Watson",
     "followers": 220, 
     "description": "Actress", 
     "country": "UK"}

]

def format_data(account):
    
    acc_name=account["name"]
    acc_des=account["description"]
    acc_country=account["country"]
    return f"{acc_name} a {acc_des} from {acc_country}"

def check_answer(user_guess,a_followers,b_followers):
    if a_followers >b_followers:
        return user_guess == "a"
    else:
        return user_guess == "b"

score =0

print(logo)
account_b=random.choice(data)
game_Should_continue= True

while game_Should_continue:
    
    account_a = account_b
    account_b = random.choice(data)
    if account_a == account_b:
        account_b =random.choice(data)

    print("====================================")
    print (f"Compare A: {format_data(account_a)}")
    print(vs)
    print (f"Compare B: {format_data(account_b)}")
    print("====================================\n")


    guess=input("Who has more followers? Type 'A' or 'B': ").lower()


    a_follower_count= account_a["followers"]
    b_follower_count=account_b["followers"]
    is_correct = check_answer(guess,a_follower_count,b_follower_count)

    if is_correct:
        score += 1
        print(f"✅ You're right ! \n🔥Current Score:{score} \n")
    else:
        print(f"\n{game_over} \n 🔥Final Score:{score}")
        game_Should_continue =False