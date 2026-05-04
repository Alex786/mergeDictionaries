'''
mergeDictionaries.py
Alexander Brown
HW 14 Merge Dictionaries
10-29-23
'''

def mergeDictionaries(listOfDict):
    mergeDict = {}
    exceptionDict = {}
    
    for dictionary in listOfDict:
        for key, value in dictionary.items():
            if key in mergeDict and key not in exceptionDict:
                ''' add key and value in exceptionDict '''
                exceptionDict[key] = [mergeDict[key], value]
                
            elif key in mergeDict and key in exceptionDict:
                ''' Add new value to existing list in exceptionDict '''
                exceptionDict[key].append(value)
                ''' Sort the list '''
                exceptionDict[key] = sorted(exceptionDict[key])
                
            else:
                ''' Add key to mergeDict '''
                mergeDict[key] = value
                
    '''Remove keys from mergeDict if they exist in exceptionDict'''
    for key in exceptionDict:
        if key in mergeDict:
            del mergeDict[key]

    return mergeDict, exceptionDict