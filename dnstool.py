import argparse
import socket
import sys
import time
from dnslib import *


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("domain")
    parser.add_argument("query", default="A", choices=["A", "NS", "MX"])
    parser.add_argument("server", nargs="?", default="8.8.8.8")
    #parser.add_argument("--timeout", type=float, default=2.0)

    args = parser.parse_args()

    domain = args.domain
    queryType = args.query
    server = args.server

    try:
        udp =  socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        udp.settimeout(2.0)
        query = DNSRecord.question(domain, queryType)
        packet = query.pack()
    except Exception as e:
        print('eror', e)

    try:
        startTime = time.time()

        udp.sendto(packet, (server, 53))
        data, address = udp.recvfrom(4096)

        endTime = time.time()
    except Exception as e:
        print('error', e)
        sys.exit(1)
    finally:
        udp.close()
####
    try:
        response = DNSRecord.parse(data)
    except Exception as e:
        print("error", e)
        
####
    
    spenttime = (endTime - startTime) * 1000
    print(f"Time: {round(spenttime, 3)} ms")
    for respons in response.rr:
        print(respons)
        

if __name__ == '__main__':
    main()