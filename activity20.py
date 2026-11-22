#act20lessgoo
anime = []
answer = input("Do you watch anime? (yes/no) --> ").lower()

while True:
    if answer == "yes":
        title = input("Title of the anime? --> ")
        anime.append(title)
        ans = input("Do you want to continue giving anime titles (yes/no) --> ").lower()
    else:
        print(anime)
        break