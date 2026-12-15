import requests
from datetime import datetime

#Logon to Dotmatics and get a token with https://arukucl.dotmatics.net/browser/api/authenticate/requestToken
#https://arukucl.dotmatics.net/browser/api/studies/experiment/completeExperiment/138951
site = "https://arukucl.dotmatics.net/browser/api/studies" 
#username = "" ### change to a correct ISID to authenticate
#password = "" ### change to a correct password for above ISID to authenticate
#browser_token = base64.b64encode(f"{username}:{password}".encode()).decode()
#token_url = "/browser/api/authenticate/inventory"
#token_headers = {"authorization": "Basic " + browser_token}
#token_response = requests.get(site + token_url, headers=token_headers)
#inv_token = token_response.json().get("token")
logFile = open('Completion log.csv','w')
logFile.write(f"Started at {datetime.now()}\n")
logFile.write("Row Number,Experiment ID,Transfer Code,Transfer Message,Complete Code, Complete Message\n")
inv_token = "HM6HI-YT2X0-L9A7I-GCYQN-MDSK7"
exptIds = [158548,158507,158308,158089,158048,157707,157689,157568,157514,157389,157291,157231,157031,157032,157010,
156731,156691,156248,156191,156094,156087,155592,155550,155333,155193,155023,153433,150772,150747,150711,
150687,150688,150629,150630,150614,150615,150610,150612,150605,150606,150604,150595,150597,150598,150600,
150594,150587,150567,150551,150207,150187,150007,149931,149930,149769,149762,149761,149749,149728,149607,
149608,148953,148748,148712,148711,148673,148672,148674,148494,147727,147708,146531,146532,146408,146394,
146387,146239,146233,146208,146087,146065,146051,146043,146045,146046,146047,146038,146042,146027,145933,
145913,145911,145908,145896,145827,145814,145740,145374,145373,145377,145367,145368,145369,145307,145308,
145287,145271,145254,145253,145252,145247,145212,145134,145136,145128,145115,145108,145078,145072,145071,
145048,145047,145052,145009,144960,144947,144769,144751,144752,144719,144720,144713,144718,144649,144612]
ctr = 0
listLength = len(exptIds)
for exptId in exptIds:
    endpoint_url = "/experiment/completeExperiment/" + str(exptId)
    payload = {
        "countersignerIsid": "fkuenzi"
        , "comment": "Complete old experiments" 
        , "signAfterCompletion": True
    }
    headers = {
        "authorization": "Bearer " + inv_token,
        "content-type": "application/json" 
    }
    transf = site + "/experiment/alternateIsid/" + str(exptId) + "/fkuenzi"
    #/experiment/alternateIsid/138953/fkuenzi
    transfResp = requests.put(transf, headers=headers)
    try :
        transfResult = transfResp.json()
#        transfMsg = f"code: {transfResult['httpStatus']}, Message: {transfResult['message']}"
        transfMsg = f"{transfResult['httpStatus']},{transfResult['message']}"
        if transfResult['httpStatus'] == 401:
            logFile.write(f"{str(exptId)} not completed")
            break
    except:
        transfMsg = f"{transfResp},"

    postx = site + endpoint_url
    response = requests.put(postx, json=payload, headers=headers)
    try :
        result = response.json()
#        resultMsg = f"code: {result['httpStatus']}, Message: {result['message']}"
        resultMsg = f"{result['httpStatus']},{result['message']}"
    except:
        resultMsg = f"{response},"
    ctr += 1
    # logFile.write(f"{str(ctr)}, {str(exptId)},{resultMsg}\n")
    # print (f"{str(ctr)} of {listLength}. {str(exptId)}: Complete = {resultMsg}")

    logFile.write(f"{str(ctr)},{str(exptId)},{transfMsg},{resultMsg}\n")
    print (f"{str(ctr)} of {listLength}. {str(exptId)}: Transfer={transfMsg}, Complete = {resultMsg}")
logFile.write(f"Finished {listLength} experiments at {datetime.now()}\n")
logFile.close()
