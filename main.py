from dataclasses import dataclass
from formatting import *
from validation import *


@dataclass
class User:

    username        : str
    total_count     : int
    correct_counts  : int
    incorrect_counts: int
    accuracy        : float


@dataclass
class Coin:

    coin_name  : str
    coin_value : int
    coin_weight: float


@dataclass
class CoinBag:

    coin_name : str
    bag_value : int
    bag_weight: int


coins = [
    Coin("£2" , 200, 12.00),
    Coin("£1" , 100,  8.75),
    Coin("50p",  50,  8.00),
    Coin("20p",  20,  5.00),
    Coin("10p",  10,  6.50),
    Coin("5p" ,   5,  3.25),
    Coin("2p" ,   2,  7.12),
    Coin("1p" ,   1,  3.56)
]

coin_bags = [
    CoinBag("£2", 2000, 120),
    CoinBag("£1", 2000, 175),
    CoinBag("50p",1000, 160),
    CoinBag("20p",1000, 250),
    CoinBag("10p", 500, 325),
    CoinBag("5p",  500, 325),
    CoinBag("2p",  100, 356),
    CoinBag("1p",  100, 356),
]

coin_lookup = {coin.coin_name: coin for coin in coins}

coin_bag_lookup = {coin_bag.coin_name: coin_bag for coin_bag in coin_bags}

users = []

def pull_data():
    pass


def push_data():
    pass


def new_user(username, users):
    if username not in users:
        return User(username, 0, 0, 0, 0)
        print(f"New user '{username}' created")
    else:
        print(f"\nThe username '{username}' is already saved")

def login(username, users):
    for user in users:
        if username == user:
            return user

def display_volunteer_stats(users):
    for user in users:
        print(
            f"\nVolunteer: {user.username}"
            f"\nBags counted: {user.total_count}"
            f"\nAccuracy: {user.accuracy:.2f}%"
        )


def display_total():
    pass


def main():
    options = ["Login", "Signup"]

    format_title("Coin Counter")
    format_subtitle("Options")
    format_list(options)

    option = validate_option_input(input("\nOption: "), options)
    
    match option:
        case '1':
            login(input("\nUsername: "))
        case '2':
            username = input("\nUsername: ")
            users.append(new_user(username, users))
        
    display_volunteer_stats(users)

    coin_type = validate_coin_input(input("\nEnter Coin type (£x, xp): "), coin_lookup)
    
    bag_weight = input("\nBag Weight: ")



if __name__ == "__main__":
    main()


