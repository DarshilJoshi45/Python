# create default argument function getBytes that returns total bytes of Gigabytes, megabytes and 
# kilobytes and bytes where megabytes and kilobytes and bytes should be optional 

def getBytes(gigabytes , megabytes = 0 , kilobytes = 0 , bytes = 0):
print(gigabytes)
print(megabytes)
print(kilobytes)
print(bytes)
    totalbytes = gigabytes *1024 *1024 *1024 + megabytes 

