def validate_option_input(option_input, valid_options):
    #while option_input not in valid_options:
        #print(f"\n'{option_input}' is not a valid option")
    return option_input

def validate_coin_input(coin_input, valid_coins):
    while coin_input not in valid_coins:
        print(f"\n'{coin_input}' is not a valid coin")
        
        if "£" in coin_input or "p" in coin_input:
            print("Please enter a valid coin amount")
        else:
            print(f"'{coin_input}' does not contain '£' or 'p'")
            try: int(coin_input)
            except: print("Please enter a valid coin amount in '£x' or 'xp' format")
            else: print("Please use either '£x' or 'xp' format")

        coin_input = input("\nEnter Coin type (£x, xp): ")
    return coin_input
    

