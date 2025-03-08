import socket
import sys
import re
import os

serverName = ""
serverPort = -1
port_number = -1
is_connected = False
retr_count = 0

clientSocket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# commands are case sensitive! Change command parsers for client: Update, should be handled
# handle what happens if replys are error codes!: Update, should be done
# Update what happens if command has a syntax error, example GET does not have a pathname

def main():
    global port_number
    port_number = int(sys.argv[1])
    global is_connected

    while True:
        line = sys.stdin.readline()
        if line == '':
            if is_connected == True:
                clientSocket.close()
                is_connected = False
            sys.exit()

        sys.stdout.write(line)

        if is_connected == False:
            connect_to_server(line)
            continue
        if is_connected == True:
            valid_quit = parse_quit(line)
            if valid_quit == True:
                quit_process()
            pathname, valid_get = parse_get(line)
            if valid_get == True:
                get_processor(pathname)
                continue
            host_name, port_name, valid_connect = parse_connect(line)
            if valid_connect == True:
                quit_command = "QUIT\r\n"
                sys.stdout.write("QUIT accepted, terminating FTP client\r\n")
                sys.stdout.write("QUIT\r\n")
                clientSocket.send(quit_command.encode())
                quit_response = clientSocket.recv(1024)
                new_response = quit_response.decode()

                if new_response.startswith("4") or new_response.startswith("5"):
                    ftp_reply_parser(new_response)
                    continue
                
                ftp_reply_parser(quit_response.decode())
            
                connect_to_server(line)
                continue
            if not line.startswith("GET") and not line.startswith("CONNECT") and not line.startswith("QUIT"):
                sys.stdout.write("ERROR -- Command Unexpected/Unknown\r\n")
                continue        
            clientSocket.send(line.encode())
            error_msg = clientSocket.recv(1024)
            ftp_reply_parser(error_msg.decode())
    # todo
    # main loop of the project
    return 

def connect_to_server(ftp_input):
    global is_connected
    global clientSocket
    global retr_count
    new_serverName, new_serverPort, valid_connect = parse_connect(ftp_input)

    if valid_connect:
        if is_connected == True:
            clientSocket.close()
            is_connected = False
            clientSocket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            retr_count = 0

        try:
            clientSocket.connect((new_serverName, new_serverPort))
            sys.stdout.write(f"CONNECT accepted for FTP server at host {new_serverName} and port {new_serverPort}\r\n")
            modifiedSentence = clientSocket.recv(1024)
            
            new_modified_sentence = modifiedSentence.decode()
            if new_modified_sentence.startswith("4") or new_modified_sentence.startswith("5"):
                ftp_reply_parser(new_modified_sentence)
                return

            ftp_reply_parser(modifiedSentence.decode())
            valid_connect = True
            is_connected = True
            serverName, serverPort = new_serverName, new_serverPort

            user_command = "USER anonymous\r\n"
            sys.stdout.write(user_command)
            clientSocket.send(user_command.encode())
            user_respond = clientSocket.recv(1024)
            new_user_respond = user_respond.decode()
            if new_user_respond.startswith("4") or new_user_respond.startswith("5"):
                ftp_reply_parser(new_user_respond)
                return
            ftp_reply_parser(user_respond.decode())

            pass_command = "PASS guest@\r\n"
            sys.stdout.write(pass_command)
            clientSocket.send(pass_command.encode())
            pass_respond = clientSocket.recv(1024)
            new_pass_respond = pass_respond.decode()
            if new_pass_respond.startswith("4") or new_pass_respond.startswith("5"):
                ftp_reply_parser(new_pass_respond)
                return
            ftp_reply_parser(pass_respond.decode())

            syst_command = "SYST\r\n"
            sys.stdout.write(syst_command)
            clientSocket.send(syst_command.encode())
            syst_respond = clientSocket.recv(1024)
            new_syst_respond = syst_respond.decode()
            if new_syst_respond.startswith("4") or new_syst_respond.startswith("5"):
                ftp_reply_parser(new_syst_respond)
                return
            ftp_reply_parser(syst_respond.decode())

            type_command = "TYPE I\r\n"
            sys.stdout.write(type_command)
            clientSocket.send(type_command.encode())
            type_respond = clientSocket.recv(1024)
            new_type_respond = type_respond.decode()
            if new_type_respond.startswith("4") or new_type_respond.startswith("5"):
                ftp_reply_parser(new_type_respond)
                return
            ftp_reply_parser(type_respond.decode())

        except Exception as e:
            sys.stdout.write(f"CONNECT failed\r\n")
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
    
    global port_number, retr_count

    my_ip = socket.gethostbyname(socket.gethostname())

    host_address = my_ip.replace(".", ",")

    first_port_num = port_number // 256
    second_port_num = port_number % 256
    
    host_port = host_address + "," + str(first_port_num) + "," + str(second_port_num) + "\r\n"

    data_socket = create_listening_socket(port_number)
    if data_socket == None:
        sys.stdout.write("GET failed, FTP-data port not allocated.\r\n")
        return

    port_request = f"PORT {host_port}"
    sys.stdout.write(f"GET accepted for {pathname}\r\n")
    sys.stdout.write(port_request)

    clientSocket.send(port_request.encode())
    response = clientSocket.recv(1024)

    new_response = response.decode()
    if new_response.startswith("4") or new_response.startswith("5"):
        ftp_reply_parser(new_response)
        return
    
    ftp_reply_parser(response.decode())

    port_number += 1
    
    retr_request = f"RETR {pathname}\r\n"
    sys.stdout.write(retr_request)
    clientSocket.send(retr_request.encode())

    # need to recieve error message but only recieves if it is sent
    file_response = clientSocket.recv(1024)
    new_file_response = file_response.decode()
    if new_file_response.startswith("4") or new_file_response.startswith("5"):
        ftp_reply_parser(new_file_response)
        return
    ftp_reply_parser(file_response.decode())

    conn, addr = data_socket.accept()
    
    if not os.path.exists("retr_files"):
        os.makedirs("retr_files")

    retr_count += 1
    file_path = f"retr_files/file{retr_count}"


    with conn, open(file_path, "wb") as file:
        while True:
            file_data = conn.recv(4096)
            if not file_data:
                break
            file.write(file_data)
    
    data_socket.close()
    

    retr_response = clientSocket.recv(1024)
    new_retr_response = retr_response.decode()

    if new_retr_response.startswith("4") or new_retr_response.startswith("5"):
        ftp_reply_parser(new_retr_response)
        return
    
    ftp_reply_parser(retr_response.decode())

    return

def quit_process():

    quit_command = "QUIT\r\n"
    sys.stdout.write("QUIT accepted, terminating FTP client\r\n")
    sys.stdout.write("QUIT\r\n")
    clientSocket.send(quit_command.encode())
    quit_response = clientSocket.recv(1024)
    new_response = quit_response.decode()

    if new_response.startswith("4") or new_response.startswith("5"):
        ftp_reply_parser(new_response)
        return
    
    ftp_reply_parser(quit_response.decode())

    clientSocket.close()

    sys.exit()


def create_listening_socket(port_num):
    try:
        data_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        data_socket.bind(("", port_num))
        data_socket.listen(1)
        return data_socket
    except:
        return None


def parse_get(ftp_input):
    get_command_pattern = r"^(GET)(\s+)([\x21-\x7E][\x20-\x7F]*)\r\n$"

    match = re.match(get_command_pattern, ftp_input)

    if match:
        pathname = match.group(3)

        return pathname, True
    else:
        return "", False


def parse_connect(ftp_input):
    connect_command_pattern = r"^(CONNECT)(\s+)([A-Za-z][A-Za-z0-9\-]*(?:\.[A-Za-z][A-Za-z0-9\-]*)*)(\s+)(6553[0-5]|655[0-2][0-9]|65[0-4][0-9]{2}|6[0-4][0-9]{3}|[1-5][0-9]{4}|[1-9][0-9]{0,3}|0)\r\n$"
    match = re.match(connect_command_pattern, ftp_input)

    if re.match(connect_command_pattern, ftp_input):
       host_name = match.group(3)
       port = int(match.group(5))

       return host_name, port, True
    else:
        return "", -1, False


def parse_quit(ftp_input):
    quit_command_pattern = r"^(QUIT)\r\n$"

    match = re.match(quit_command_pattern, ftp_input)

    if match:
        return True
    else:
        return False

if __name__ == "__main__":
    main()