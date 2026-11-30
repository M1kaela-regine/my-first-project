#  Favorite Season Checker
season = ''
seasons = ['Summer','Spring', 'Winter','Fall']
while season not in seasons:
    season = input("Enter your favorite season ")
   
    if season in seasons:
        print("Your favorite season is " + season)
    else:
        print("Season is invalid, try again")