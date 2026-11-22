anime = ['jjk','hxh','blackclover','classroom of the elite','demon slayer','naruto']
print(anime)

anime.append("bleach")

print(anime)
print(anime[6])

anime.insert(1, "one piece")

print(anime)
print(anime[1])

print(anime[2:7])

anime.remove("hxh")

print(anime)

print(anime.pop(3))
print(anime)

print("one piece" in anime)
print("naruto" in anime)