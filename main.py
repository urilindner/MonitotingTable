def find_interface(ip_parts, routing_table):
    """
    find where to send the messege
    :param ip_parts:
    :param routing_table:
    :return:
    """
    interface = None

    for row in reversed(routing_table):
        destination = []
        mask = []

        for part in row[0].split("."):
            destination.append(int(part))

        for part in row[1].split("."):  #מסכה
            mask.append(int(part))

        match = True

        for i in range(4):
            result = ip_parts[i] & mask[i] #עובר חלק חלק בIP

            if result != destination[i]:
                match = False
                break

        if match == True:
            interface = row[2]
            break

    return interface

def checkIp(Ip):
    """
    check f ip is valid
    :param Ip:
    :return:
    """
    i=0
    isValid = True
    parts = Ip.split(".")
    if(len(parts) != 4):
        isValid = False
    while i < 4 and isValid:
        if(parts[i].isdigit() == False or int(parts[i]) < 0 or int(parts[i]) > 255):
            isValid = False
        i = i + 1
    return isValid

IP = input("Enter an Ip: ")
if(checkIp(IP)):
    print("Ip Valid")
else:
    print("Ip invalid")

routing_table = []
file = open("route_table.txt", "r")

for line in file:
    parts = line.split()
    routing_table.append(parts)

file.close()

ip_parts = []
for part in IP.split("."):
    ip_parts.append(int(part))

interface = find_interface(ip_parts, routing_table)

if interface is not None:
    print(f"IP will be routed through: {interface}")
else:
    print("No matching route found")