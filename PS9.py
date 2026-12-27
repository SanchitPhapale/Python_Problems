# f = open("poem.txt", "r")
# c = f.read()
# if("twinkle" in c):
#   print("Twinkle is present in the poem")
#   print("Content of the file:", c)
# else:
#   print("Twinkle is not present in the poem")
# f.close()



# import random
# def game():
#   print("You are playing a game")
#   score = random.randint(1, 100)
#   with open("score.txt") as f:
#     hiscore = f.read()
#     if (hiscore != ""):
#       hiscore = int(hiscore)
#     else:
#       hiscore = 0  
#   print(f"Your Score:{score}")
#   if (score > hiscore):
#    with open("score.txt", "w") as f:
#     f.write(str(score))
#     return score
# game()



# def Table(n):
#   table = ""
#   for i in range(1, 21):
#     table+= f"{n} x {i} = {n*i}\n"
#     with open(f"tables/table_{n}.txt", "w") as f:
#       f.write(table)
# for i in range(1, 21):  
#   Table(i)




# word = "Donkey"
# with open("file.txt", "r") as f:
#   content = f.read()
#   contentNew = content.replace(word, "######")
# with open("file.txt", "w") as f:
#   f.write(contentNew)



# with open("log.txt", "r") as f:
#   content = f.read()
# if("python" in content):
#  print("The Word is present")
# else:
#   print("The word is not present")




# with open("log.txt") as f:
#   lines = f.readline()
# lineNo = 1
# for line in lines:
#  if("python" in line):
#   print(f"The Word is present at line no.: ", {lineNo})
#   break
#   lineNo = lineNo  + 1
#  else:
#   print("The word is not present")




# with open("this.txt", "r") as f:
#   content = f.read()
# with open("this_copy.txt", "w") as f:
#   f.write(content)  



# with open("this.txt") as f:
#   content1 = f.read()
# with open("poem.txt") as f:
#   content2 = f.read()
# if(content1 == content2):
#   print("Content is Sam in both File")
# else:
#   print("Not Same File")



# with open("this.txt") as f:
#   content1 = f.read()
# with open("this_copy.txt") as f:
#   content2 = f.read()
# if(content1 == content2):
#   print("Content is Same in both File")
# else:
#   print("Not Same File")   




# with open("empty.txt", "w") as f:
#   f.write("")




# with open("old.txt", "r") as f:
#   content = f.read()
# with open("new.txt", "w") as f:
#   f.write(content)  



