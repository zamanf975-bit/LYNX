import cowsay
import ipaddress
import sys
import socket
from datetime import datetime

#     "  the   banner"
kitty=cowsay.kitty("HELLO THERE ! WELCOME TO OUR PORT SCANNER")
print(kitty) 
target=input("Enter the IP address: ")


# cheacking if the given ip is valid or not
while True:
    ip=target

    try:
        ipaddress.ip_address(ip)   
        target=ip
        break                         
    except ValueError:
        print("Invalid IP!\n")





print("-" * 50)
print("Scanning Target: " + target)
print("Scanning started at: " + str(datetime.now()))
print("-" * 50)

# for open ports 
open_ports = []   
 
try:
    # Scans ports 1 to 65 
    for port in range(1, 65):
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        socket.setdefaulttimeout(0.5)
        
        result = s.connect_ex((target, port))
        if result == 0:
            print(f"Port {port} is open")
            open_ports.append(port)   
        
        s.close()
#cheacking for exceptions        
except KeyboardInterrupt:
    print("\nExiting Program ")
    sys.exit()

except socket.gaierror:
    print("\nHostname Could Not Be Resolved ")
    sys.exit()

except socket.error:
    print("\nServer not responding ")
    sys.exit()

# showing the result of scan
print("\n" + "-" * 50)
print("Scan Completed!")
print("Open Ports:")

if open_ports:
    for p in open_ports:print(f" - Port {p} is open")
else:print("No open ports found.")
print("-" * 50)