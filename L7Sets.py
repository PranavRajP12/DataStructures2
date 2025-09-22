
chess={"Pranav","Pratik","Aroosh","Jisnu","Rudranil","Sagnik","Pratip","Ratnesh"}

football={"Ayush","Jisnu","Ratnesh","Joyraj","Vhabya","Pratik","Rudranil","Arsvam"}

print(chess)
print(football)
print(type(chess))
print(type(football))

#Combines sets and remove duplicates
print(chess.union(football))

#Returns Common items(in both sets)
print(chess.intersection(football))

#Returns those who like one game but not other game
print(chess.difference(football))
print(football.difference(chess))


#Returns those who play only one game
print(chess.symmetric_difference(football))