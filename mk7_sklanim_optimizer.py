# Mario Kart 7 Skeletal Animation Optimizer
# Can optimize .json animations.
# You could probably use this for other cfgx games as well.
# Written by Somwonere.

import json
import sys
import os.path
from pathlib import Path # Sorry if paths are kinda not well made

decimalRoundCheck = 3 # Used to round since CTR does slightly changes the values, especially on rotations
filePath = sys.argv[1]

def jsonWrite(jsonData = [], fileName = ""):
    json_outPath = str(Path(fileName).parent.resolve())
    Path(json_outPath + "/json_out/").mkdir(parents=True, exist_ok=True)
    print(json_outPath)
    with open(json_outPath + "/json_out/" + Path(str(fileName)).name, 'w') as f:
        json.dump(jsonData,f,indent=2)
    print("File " + fileName + " optimised")

def jsonOptimize(fileName = "", framesDecrement = False):
    with open(fileName, "r") as f:
        data = json.load(f)
    if framesDecrement == True:
        data["FramesCount"] -= 1
    #print(data)
    #print(data["TargetAnimGroupName"])
    if data["TargetAnimGroupName"] != "SkeletalAnimation":
        print("TargetAnimGroupName isn't SkeletalAnimation")
        return
    
    boneCount = len(data["Elements"])
    #print("Bones with keyframes count:", boneCount)
    
    boneNames = []  
    boneTypes = []
    for i in range(boneCount):
        boneNames.append(data["Elements"][i]["Name"])
        boneTypes.append(data["Elements"][i]["Content"]["$type"])
    #print(boneNames,boneTypes)
    if not all(x == 'SPICA.Formats.CtrGfx.Animation.GfxAnimQuatTransform, SPICA' for x in boneTypes):
        print("A bone isn't a GfxAnimQuatTransform")
        return
    all_rootCheck = "all_root" in boneNames
    headCheck = "head" in boneNames
    if not headCheck: print("Head keyframes don't exist")
    
    for i in range(boneCount):
        TranslationCheck = []
        RotationCheck = []
        ScaleCheck = []
        
        for j in ["X","Y","Z"]: #Translation
            ValueList = []
            for k in range(len(data["Elements"][i]["Content"]["Translations"]["$values"])):
                ValueList.append(round(data["Elements"][i]["Content"]["Translations"]["$values"][k][j],decimalRoundCheck))
            TranslationCheck.append(all(x == ValueList[0] for x in ValueList))
            #print(ValueList)
        
        for j in ["X","Y","Z","W"]: #Rotation
            ValueList = []
            for k in range(len(data["Elements"][i]["Content"]["Rotations"]["$values"])):
                ValueList.append(round(data["Elements"][i]["Content"]["Rotations"]["$values"][k][j],decimalRoundCheck))
            RotationCheck.append(all(x == ValueList[0] for x in ValueList))
            #print(ValueList)
        
        for j in ["X","Y","Z"]: #Scale
            ValueList = []
            for k in range(len(data["Elements"][i]["Content"]["Scales"]["$values"])):
                ValueList.append(round(data["Elements"][i]["Content"]["Scales"]["$values"][k][j],decimalRoundCheck))
            ScaleCheck.append(all(x == ValueList[0] for x in ValueList))
            #print(ValueList)
        
        #print(TranslationCheck)
        #print(RotationCheck)
        #print(ScaleCheck)

        TranslationOptimize = all(TranslationCheck)
        RotationOptimize = all(RotationCheck)
        ScaleOptimize = all(ScaleCheck)
        
        if TranslationOptimize == True: data["Elements"][i]["Content"]["Translations"]["$values"] = data["Elements"][i]["Content"]["Translations"]["$values"][:1]
        if RotationOptimize == True: data["Elements"][i]["Content"]["Rotations"]["$values"] = data["Elements"][i]["Content"]["Rotations"]["$values"][:1]
        if ScaleOptimize == True: data["Elements"][i]["Content"]["Scales"]["$values"] = data["Elements"][i]["Content"]["Scales"]["$values"][:1]
    
    jsonWrite(data, fileName)

def loadJson(fileName = "", framesDecrement = False):
    if fileName[-5:] == ".json":
        try: jsonOptimize(fileName,framesDecrement)
        except: print(".json " + fileName + " may be invalid") # unless it isn't...
    else: print("File " + fileName + " isn't a .json")

def usage():
    print("Usage: python " + sys.argv[0] + "single_anim_file.json|folder_with_json_anims")
    sys.exit(1)

if len(sys.argv) == 2:
    framesDecrement = bool(input("Should the frame count be subtracted by one? (useful for CTRStudio .anim imports)\n(type in nothing for no, type in something for yes)\n"))
    #print(framesDecrement)
    if Path(filePath).is_file():
        loadJson(filePath,framesDecrement)
    elif Path(filePath).is_dir():
        for i in os.listdir(filePath): loadJson(os.path.join(filePath,i),framesDecrement)
    else:
        print("File/folder " + sys.argv[1] + " does not exist")
        usage()
    
    print("Enjoy your custom animations!")
else: usage()