import time

start = time.time()

file = open("Day1Data.txt", "r")
content = list(file.read())
file.close()

formatedData=[]
temp=""
for i in content:
    if i == "\n":
        formatedData.append(int(temp))
        temp=""
    else:
        temp+=i

#quick patch for last element to be added
formatedData.append(int(temp))

itemCounter={}
for i in formatedData:
    #if new number has been encountered 
    if not(i in itemCounter):
        itemCounter[i]=1
    else:
        itemCounter[i]+=1

itemCounter=dict(sorted(itemCounter.items(), key=lambda item: item[1]))

answer=1
#part 1
for i in list(itemCounter)[-3:]:
    answer*=i
  
#part 2
answer2=1
for i in list(itemCounter)[0:3]:
    answer2*=i
print("Answer: ", answer)
print("Answer2: ", answer2)
end = time.time()
print(f"time elapsed: {end - start:.2f} seconds")