import socket
import Connect
import sys
import re

serverName = ""
serverPort = -1
port_number = -1
is_connected = False

clientSocket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# commands are case sensitive! Change command parsers for client

def main():
    global port_number
    port_number = int(sys.argv[1])
    global is_connected

    while True:
        line = sys.stdin.readline()
        if line == '':
            # close connection 
            # exit
            sys.exit()
        if is_connected == False:
            connect_to_server(line)
        
    # todo
    # main loop of the project
    return 

def connect_to_server(ftp_input):
    serverName, serverPort, valid_connect = Connect.parse_connect(ftp_input)

    if valid_connect:
        try:
            clientSocket.connect((serverName, serverPort))
            sys.stdout.write(f"CONNECT accepted for FTP server at host {serverName} and port {serverPort}\r\n")
            modifiedSentence = clientSocket.recv(1024)

            ftp_reply_parser(modifiedSentence.decode())
            valid_connect = True

            user_command = "USER anonymous\r\n"
            sys.stdout.write(user_command)
            clientSocket.send(user_command.encode())
            user_respond = clientSocket.recv(1024)
            ftp_reply_parser(user_respond.decode())

            pass_command = "PASS guest@\r\n"
            sys.stdout.write(pass_command)
            clientSocket.send(pass_command.encode())
            pass_respond = clientSocket.recv(1024)
            ftp_reply_parser(pass_respond.decode())

            syst_command = "SYST\r\n"
            sys.stdout.write(syst_command)
            clientSocket.send(syst_command.encode())
            syst_respond = clientSocket.recv(1024)
            ftp_reply_parser(syst_respond.decode())

            type_command = "TYPE I\r\n"
            sys.stdout.write(type_command)
            clientSocket.send(type_command.encode())
            type_respond = clientSocket.recv(1024)
            ftp_reply_parser(type_respond.decode())

            # recieve reply from server
            # output reply using reply parser
        except:
            sys.stdout.write("CONNECT failed\r\n")
    else:
        sys.stdout.write("CONNECT failed\r\n")

def ftp_reply_parser(modified_sentence):
    server_reply_pattern = r"^([1-5][0-9]{2})(\s+)([\x21-\x7E][\x20-\x7F]*)\r\n$"

    match = re.match(server_reply_pattern, modified_sentence)
    if match:
        reply_code = match.group(1)
        reply_text = match.group(3)

        reply = f"FTP reply {reply_code} accepted. Text is {reply_text}\r\n"

        sys.stdout.write(reply)
        return
    if not re.match(r"^[1-5][0-9]{2}", modified_sentence):
        sys.stdout.write("ERROR -- reply-code\r\n")
        return
    if not re.search(r"[1-5][0-9]{2}\s+([\x21-\x7E][\x20-\x7F]*)", modified_sentence):
        sys.stdout.write("ERROR -- reply-text\r\n")
        return
    if not re.search(r"\r\n", modified_sentence):
        sys.stdout.write("ERROR -- <CRLF>")
        return

                
def get_processor(pathname):

    global port_number

    my_ip = socket.gethostbyname(socket.gethostname())

    host_address = my_ip.replace(".", ",")

    first_port_num = port_number // 256
    second_port_num = port_number % 256
    
    host_port = host_address + "," + str(first_port_num) + "," + str(second_port_num) + "\r\n"

    port_request = f"PORT {host_port}"

    sys.stdout.write(f"GET accepted for {pathname}\r\n")
    sys.stdout.write(port_request)

    clientSocket.send(port_request.encode())
    response = clientSocket.recv(1024)
    ftp_reply_parser(response.decode())

    port_number += 1

    retr_request = f"RETR {pathname}\r\n"
    sys.stdout.write(retr_request)

    clientSocket.send(retr_request.encode())
    retr_response = clientSocket.recv(1024)
    ftp_reply_parser(retr_response.decode())

    return

def quit_process():

    quit_command = "QUIT\r\n"
    sys.stdout.write("QUIT accepted, terminating FTP client\r\n")
    sys.stdout.write("QUIT\r\n")
    clientSocket.send(quit_command.encode())
    quit_response = clientSocket.recv(1024)
    ftp_reply_parser(quit_response.decode())

    clientSocket.close()

    sys.exit()
