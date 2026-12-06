import socket
target = input("Enter target IP: ")
open_count = 0
ports = [21, 22, 80, 443, 8080]
for port in ports:
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1)
    result = s.connect_ex((target, port))
    if result == 0:
          open_count = open_count + 1
          print(f"Port {port} : OPEN")
    else:
          print (f"Port {port} : Closed")
print(f"Total open Ports : {open_count}")
s.close()

