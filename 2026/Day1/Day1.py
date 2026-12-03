with open("input.txt") as f:
    inp = f.read().split("\n")
inpFreqMap={}
for num in inp:
    num=int(num)
    if(num in inpFreqMap):
        inpFreqMap[num]+=1
    else:
        inpFreqMap[num]=1

#TODO : make own sort function
vals = list(inpFreqMap)
vals.sort(key=inpFreqMap.get)

threeMostCommon = vals[-1]*vals[-2]*vals[-3]
threeLeastCommon = vals[0]*vals[1]*vals[2]

print("Product 3 Most Common : ",threeMostCommon, "\nProduct 3 Lease Common : ", threeLeastCommon)




