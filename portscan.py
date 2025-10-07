import socket
from datetime import datetime

# Prompt user for target IP address and port range
target = input("Enter the IP address to scan: ")
start_port = int(input("Start port: "))
end_port = int(input("End port: "))

# Print some formatting
print("-" * 60)
print(f"Scanning target: {target}")
print("Scanning started at: " + str(datetime.now()))
print("-" * 60)

# Scan specified ports
for port in range(start_port, end_port + 1):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    socket.setdefaulttimeout(1)
    result = s.connect_ex((target, port))

    # Check if port is open
    if result == 0:
        try:
            service = socket.getservbyport(port)
        except:
            service = "Unknown"
        print(f"[+] Port {port} ({service}) is OPEN")
    else:
        print(f"[-] Port {port} is CLOSED")

    # Close the socket and finish checking the next port
    s.close()

# Print finishing formatting
print("-" * 60)
print("Scanning finished at: " + str(datetime.now()))

print("-" * 60)
