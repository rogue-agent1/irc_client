#!/usr/bin/env python3
"""Simple IRC client."""
import sys, socket
def irc_connect(server,port,nick,channel):
    s=socket.socket(); s.settimeout(300); s.connect((server,port))
    s.send(f'NICK {nick}\r\nUSER {nick} 0 * :{nick}\r\n'.encode())
    buffer=''
    while True:
        data=s.recv(4096).decode('utf-8',errors='replace')
        if not data: break
        buffer+=data
        while '\r\n' in buffer:
            line,buffer=buffer.split('\r\n',1)
            if line.startswith('PING'): s.send(f'PONG {line[5:]}\r\n'.encode())
            elif '376' in line or '422' in line: s.send(f'JOIN {channel}\r\n'.encode())
            print(line)
if len(sys.argv)<4:
    print("Usage: irc_client <server> <nick> <channel>")
    print("Example: irc_client irc.libera.chat mybot #test")
else:
    irc_connect(sys.argv[1],6667,sys.argv[2],sys.argv[3])
