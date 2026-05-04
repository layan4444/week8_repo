def detector(data):

    if data["failed_logins"] > 10 or data["port"] in [4444, 5555]:

        return "anomaly"

    return "normal"

 

def analyzer(data):

    reasons = []

 

    if data["failed_logins"] > 10:

        reasons.append("High failed logins")

 

    if data["port"] in [4444, 5555]:

        reasons.append("Suspicious port")

 

    if data["bytes_sent"] > 8000:

        reasons.append("High data transfer")

 

    return reasons

 

def reporter(result, reasons):

    return {

        "result": result,

        "reasons": reasons,

        "severity": "HIGH" if result == "anomaly" else "LOW"

    }

 

 

# Test example

data = {

    "bytes_sent": 9000,

    "bytes_received": 2000,

    "failed_logins": 15,

    "request_count": 50,

    "port": 4444

}

 

result = detector(data)

reasons = analyzer(data)

report = reporter(result, reasons)

 

print(report)