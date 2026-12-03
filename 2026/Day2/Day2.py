cntMap={}
swapMap={}

path="roygbv"
program="ryvgrvvyoovvoyygyrvogorovroogoyoryyyrgvovrvoyovgovovorygvggooogrryvygrvggrgroyvvgvoyororooyroorroygvvrrryyyvgvvooyvvyvgrgogoorrvvgvyvooyvgrvovoygrryroovoogvrgyyogrryyyoovvoyyyyyvyovvooyvvoyggyoooryyryoyoyryygrovoovrooyrgogorovvrovgrvyoorvoyyovyoyroorrrvgvogyyoovoovgryrgoogovrgvoyvvoorvoovvrgyroogrovoyooyvrvgryorgyoogyvgrryggrggrvovovvroygovgyvororvgrgyroorvgvyrgvoorryroyoygovovygoorryyoooggoooyoygvgvrgooovoyovoryvrorrorgygyrgogyrgggyyooovvygoyogvvoogrgoorrovvovovggvroyrvgvvvooyvovrooyroorvyyyyoygoyooogyogvvoygyrvrrroyrvoooooryovvyryovoyvgvrroooyvvvgyrgoooyooogrrorvroyyvroyvogvyvyorovooyroyrogoooryryyrrogogrgorrgrovyoyovvvvygovovovvrogggvvovrogoyvvorooyyryvoyvvrgooyvvvygrvrggvrorogvvovoorvyyvoogrgoroorvoorgvyryorvgggvyyogogyooovgrvvoovyyrrryryyroovyryvryovrgrorvrvvogoovoryoyoyrvvoorgyogvvvgogyrrvgrrvoogyrgggorvoorovrvyovyroroyoygyoyroyovyyvogoyygryvorgroyyygryvryrgrygvggvggryyyoovvyovyyygyorvvyyyorvgrrvrvyrvooooryooooogogvyrgvvggyrogovorryvvoyoorrvryyyrooroooogrogryvvvgggr"


for pos in range(len(path)):
    cntMap[pos]=0
    swapMap[path[pos]]=pos

def getDist(swapMap, path, program, cntMap=None):
    curPos=0
    distance=0
    for nextPos in program:
        nextPos=swapMap[nextPos]
        if(cntMap is not None): cntMap[nextPos]+=1
        if(nextPos<=curPos):
            distance+= (len(path)-(curPos-nextPos))
        else:
            distance+= (nextPos-curPos)
        curPos=nextPos
    return distance,cntMap

def getMaxProgram(cntMap,path):
    curPos=0
    maxDist=""
    keys=list(cntMap.keys())
    for key in keys:
        if(cntMap[key]==0):
            cntMap.pop(key)

    while(len(cntMap)>0):
        maxDist+=path[curPos]*cntMap[curPos]
        cntMap.pop(curPos)
        for i in range(len(path),0,-1):
            cand=((curPos+i)%len(path))
            if(not cand in cntMap.keys()):
                continue
            curPos=cand
    return maxDist

distance,cntMap=getDist(swapMap, path, program,cntMap)
print(distance)
print(getDist(swapMap, path, getMaxProgram(cntMap, path)))