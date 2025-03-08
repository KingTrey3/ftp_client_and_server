import sys
import socket
import re
import os

# Main sequence of the ftp sever that checks for valid command orderings 
# todo, open socket for port / retr command


def main():

    retr_command_count = 0 # this should fix the problem with 4 files instead of 2

    serverPort = int(sys.argv[1])
    serverSocket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    serverSocket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    serverSocket.bind(("0.0.0.0", serverPort))
    serverSocket.listen(1)

    stored_client_ip = ""
    stored_client_port = ""
    new_client_ip = ""
    new_stored_client_port = ""
    # print(f"listening on port {serverPort}")
    # sys.stdout.write("220 COMP 431 FTP server ready.\r\n")

    valid_user = False
    valid_pass = False
    valid_port_retr = [False, False]

    while True:

        connectionSocket, addr = serverSocket.accept()
        sys.stdout.write("220 COMP 431 FTP server ready.\r\n")
        ready_msg = "220 COMP 431 FTP server ready.\r\n"
        de_ready_msg = ready_msg.encode()
        connectionSocket.send(de_ready_msg)

        while True:
            # line = sys.stdin.readline()
            line = connectionSocket.recv(1024).decode()
            if line == '':
                sys.exit()
            if stored_client_ip != "" and stored_client_port != "":
                new_client_ip = stored_client_ip
                new_stored_client_port = stored_client_port

            sys.stdout.write(line)
            
            is_valid_quit, reply_quit = parse_ftp_input_quit_command(line)
            if is_valid_quit == False and reply_quit != "?":
                sys.stdout.write(reply_quit)
                connectionSocket.send(reply_quit.encode())
                continue
            if is_valid_quit == True and reply_quit == "221 Goodbye.\r\n":
                connectionSocket.send("221 Goodbye.\r\n".encode())
                connectionSocket.close()
                valid_user = False
                valid_pass = False
                valid_port_retr = [False, False]
                break

            if valid_user == False:

                is_valid_noop, reply_noop = parse_ftp_input_noop_command(line)
                is_valid_pass, reply_pass = parse_ftp_input_pass_command(line)
                is_valid_type, reply_type = parse_ftp_input_type_code_command(line)
                is_valid_retr, reply_retr = parse_ftp_input_retr_command(line, valid_port_retr, stored_client_ip, stored_client_port, connectionSocket)
                is_valid_port, reply_port, stored_client_ip, stored_client_port = parse_ftp_input_port_command(line)
                is_valid_syst, reply_syst = parse_ftp_input_system_command(line)

                if is_valid_noop or is_valid_pass or is_valid_type or is_valid_retr or is_valid_port or is_valid_syst:
                    sys.stdout.write("530 Not logged in.\r\n")
                    connectionSocket.send("530 Not logged in.\r\n".encode())
                    continue

                is_valid, reply = parse_ftp_input_user_command(line)
            
                
                if is_valid:
                    valid_pass = False # might have fixed 4b_1. check by pulling previous code
                    valid_user = True
                    valid_port_retr = [False, False]
                    sys.stdout.write(reply)
                    connectionSocket.send(reply.encode())
                    continue
                else:
                    if reply != "?":
                        sys.stdout.write(reply)
                        connectionSocket.send(reply.encode())
                        continue
            
            if not valid_pass:
                is_valid_noop, reply_noop = parse_ftp_input_noop_command(line)
                is_valid_type, reply_type = parse_ftp_input_type_code_command(line)
                is_valid_retr, reply_retr = parse_ftp_input_retr_command(line, valid_port_retr, stored_client_ip, stored_client_port, connectionSocket)
                is_valid_port, reply_port, stored_client_ip, stored_client_port = parse_ftp_input_port_command(line)
                is_valid_syst, reply_syst = parse_ftp_input_system_command(line)

                if is_valid_noop or is_valid_type or is_valid_retr or is_valid_port or is_valid_syst:
                    sys.stdout.write("530 Not logged in.\r\n")
                    valid_user = False
                    continue

                is_valid, reply = parse_ftp_input_user_command(line)
                if is_valid:
                    valid_user = True
                    sys.stdout.write(reply)
                    connectionSocket.send(reply.encode())
                    continue
                else:
                    if reply != "?":
                        sys.stdout.write(reply)
                        connectionSocket.send(reply.encode())
                        continue
                    

                is_valid, reply = parse_ftp_input_pass_command(line)
                if is_valid:
                    valid_pass = True
                    sys.stdout.write(reply)
                    connectionSocket.send(reply.encode())
                    continue
                else:
                    if reply != "?":
                        sys.stdout.write(reply)
                        connectionSocket.send(reply.encode())
                        continue
            
            
            is_valid_noop, reply_noop = parse_ftp_input_noop_command(line)
            if is_valid_noop and reply_noop != "?":
                sys.stdout.write(reply_noop)
                connectionSocket.send(reply_noop.encode())
                continue
            if is_valid_noop == False and reply_noop != "?":
                sys.stdout.write(reply_noop)
                connectionSocket.send(reply_noop.encode())
                continue
            
            is_valid_type, reply_type = parse_ftp_input_type_code_command(line)
            if is_valid_type and reply_type != "?":
                sys.stdout.write(reply_type)
                connectionSocket.send(reply_type.encode())
                continue
            if is_valid_type == False and reply_type != "?":
                sys.stdout.write(reply_type)
                connectionSocket.send(reply_type.encode())
                continue

            is_valid_syst, reply_syst = parse_ftp_input_system_command(line)
            if is_valid_syst and reply_syst != "?":
                sys.stdout.write(reply_syst)
                connectionSocket.send(reply_syst.encode())
                continue
            if is_valid_syst == False and reply_syst != "?":
                sys.stdout.write(reply_syst)
                connectionSocket.send(reply_type.encode())
                continue

            
            is_valid_port, reply_port, stored_client_ip, stored_client_port = parse_ftp_input_port_command(line)
            if is_valid_port:
                if valid_port_retr == [True, False]:
                    sys.stdout.write("503 Bad sequence of commands.\r\n")
                    connectionSocket.send("503 Bad sequence of commands.\r\n".encode())
                    continue
                if valid_port_retr == [False, True]:
                    sys.stdout.write("503 Bad sequence of commands.\r\n")
                    connectionSocket.send("503 Bad sequence of commands.\r\n".encode())
                    continue
                if valid_port_retr == [False, False]:
                    sys.stdout.write(reply_port)
                    connectionSocket.send(reply_port.encode())
                    valid_port_retr[0] = True
                continue
            else:
                if reply_port != "?":
                    sys.stdout.write(reply_port)
                    connectionSocket.send(reply_port.encode())
                    continue
                  
            is_valid_retr, reply_retr = parse_ftp_input_retr_command(line, valid_port_retr, new_client_ip, new_stored_client_port, connectionSocket)
            if is_valid_retr:
                if valid_port_retr == [False, False]:
                    sys.stdout.write("503 Bad sequence of commands.\r\n")
                    connectionSocket.send("503 Bad sequence of commands.\r\n".encode())
                    continue
                if valid_port_retr == [True, False]:
                    sys.stdout.write(reply_retr)
                    connectionSocket.send("250 Requested file action completed.\r\n".encode())
                    # connectionSocket.send(reply_retr.encode())
                    
                    valid_port_retr[1] = True
                    valid_port_retr = [False, False]
                    continue
            else:
                if reply_retr != "?":
                    sys.stdout.write(reply_retr)
                    connectionSocket.send(reply_retr.encode())
                    
                    continue
            
            sys.stdout.write("500 Syntax error, command unrecognized.\r\n")
            connectionSocket.send("500 Syntax error, command unrecognized.\r\n".encode())


def parse_ftp_input_user_command(ftp_input_data):
    """
    Parses FTP input to extract the username from the USER command (case-insensitive).
    
    Args:
        input_data (str): The raw FTP input string.
    
    Returns:
        str: Extracted username if the USER command is valid, else an error message.
    """
    # Regular expression to match the USER command (case-insensitive)
    user_command_pattern = r"^(?i:USER)(\s+)([\x21-\x7E][\x20-\x7F]*)\r\n$"

    # print(ftp_input_data)

    match = re.match(user_command_pattern, ftp_input_data, re.IGNORECASE)


    if re.search(r"(?i)USER", ftp_input_data):
        if match:
            username = match.group(2)  # Extract the username from the second capturing group
            return True, "331 Guest access OK, send password.\r\n"
        return False, "501 Syntax error in parameter.\r\n"
    else:
        return False, "?"


def parse_ftp_input_pass_command(ftp_input_data):
    pass_command_pattern = r"^(?i:PASS)(\s+)([\x21-\x7E][\x20-\x7F]*)\r\n$"

    match = re.match(pass_command_pattern, ftp_input_data, re.IGNORECASE)

    if re.search(r"(?i)PASS", ftp_input_data):
        if match:
            password = match.group(2)
            return True, "230 Guest login OK.\r\n"
        return False, "501 Syntax error in parameter.\r\n"
    else:
        return False, "?"
    

def parse_ftp_input_noop_command(ftp_input_data):
    # Perfect NOOP command
    noop_command_pattern = r'^(NOOP)\r\n$'
    # NOOP with extra parameters
    noop_with_params_pattern = r'(?i)^\s*NOOP\s+.*\r\n$'
    
    if re.match(noop_command_pattern, ftp_input_data, re.IGNORECASE):
        return True, "200 Command OK.\r\n"
    elif re.match(noop_with_params_pattern, ftp_input_data, re.IGNORECASE):
        return False, "501 Syntax error in parameter.\r\n"
    return False, "?"

def parse_ftp_input_system_command(ftp_input_data):
    system_command_pattern = r'^(SYST)\r\n$'

    match = re.match(system_command_pattern, ftp_input_data, re.IGNORECASE)

    if re.search(r"(?i)SYST", ftp_input_data):
        if match:
            return True, "215 UNIX Type: L8.\r\n"
        return False, "501 Syntax error in parameter.\r\n"
    else:
        return False, "?"
    

def parse_ftp_input_quit_command(ftp_input_data):
     # Perfect QUIT command
    quit_command_pattern = r'^(QUIT)\r\n$'
    # QUIT with extra parameters
    quit_with_params_pattern = r'(?i)^\s*QUIT\s+.*\r\n$'

    if re.search(r"(?i)QUIT", ftp_input_data):
        if re.match(quit_command_pattern, ftp_input_data, re.IGNORECASE):
            
            # sys.stdout.write("200 Command OK.\r\n")
            # sys.exit()
            return True, "221 Goodbye.\r\n"
        elif re.match(quit_with_params_pattern, ftp_input_data, re.IGNORECASE):
            return False, "501 Syntax error in parameter.\r\n"
        else:
            return False, "501 Syntax error in parameter.\r\n"
    return False, "?"


def parse_ftp_input_type_code_command(ftp_input_data):
    type_code_command_pattern = r'^(?i:TYPE)\s+(A|I)\r\n$'

    match = re.match(type_code_command_pattern, ftp_input_data)

    

    if re.search(r"(?i)TYPE", ftp_input_data):
        if match:
            # type_code = match.group(1)
            if re.search(r"I", ftp_input_data):
                return True, "200 Type set to I.\r\n"
            else:
                return True, "200 Type set to A.\r\n"
        else:
            return False, "501 Syntax error in parameter.\r\n"
    else:
        return False, "?"
    

stored_client_ip = None
stored_client_port = None

def parse_ftp_input_port_command(ftp_input_data):
    port_command_pattern = r'^(PORT)\s+((\d{1,3}),(\d{1,3}),(\d{1,3}),(\d{1,3}),(\d{1,3}),(\d{1,3}))\r\n$'

    match = re.match(port_command_pattern, ftp_input_data, re.IGNORECASE)

    if re.search(r"(?i)PORT", ftp_input_data):
        if match:
            numbers = list(map(int, match.group(2).split(",")))

            if all(0 <= num <= 255 for num in numbers):
                number_1 = numbers[0]
                number_2 = numbers[1]
                number_3 = numbers[2]
                number_4 = numbers[3]
                number_5 = numbers[4]
                number_6 = numbers[5]

                converted = (number_5 * 256) + number_6

                port_number = str(number_1) + "." + str(number_2) + "." + str(number_3) + "." + str(number_4) + "," + str(converted)

                stored_client_port = converted
                stored_client_ip = str(number_1) + "." + str(number_2) + "." + str(number_3) + "." + str(number_4)

                # print(stored_client_ip)
                # print(stored_client_port)                
                return True, f"200 Port command successful ({port_number}).\r\n", stored_client_ip, stored_client_port
            return False, "501 Syntax error in parameter.\r\n", "", ""
        return False, "501 Syntax error in parameter.\r\n", "", ""
    else:
        return False, "?", "", ""
    

retr_command_count = 0

def parse_ftp_input_retr_command(ftp_input_data, valid_order, stored_client_ip, stored_client_port, connectionSocket):
    retr_command_pattern = r"^(?i:RETR)(\s+)([\x21-\x7E][\x20-\x7F]*)\r\n$"

    match = re.match(retr_command_pattern, ftp_input_data, re.IGNORECASE)
    invalid_param_pattern = r"(?i)^RETR\s+([^\x21-\x7E].*|\s*)\r\n$"



    if re.search(r"(?i)RETR", ftp_input_data):
        if match:
            if valid_order == [False, False]:
                return True, "503 Bad sequence of commands.\r\n"
            file_name = match.group(2)

            if file_name[0] in ["/", "\\"]:
                new_file_name = file_name[1:]
            else:
                new_file_name = file_name
            return retr_file_process(new_file_name, stored_client_ip, stored_client_port, connectionSocket)
        if re.match(invalid_param_pattern, ftp_input_data):
            return False, "501 Syntax error in parameter.\r\n"
        else:
            return False, "?"
    else:
        return False, "?"

def retr_file_process(file_name, stored_client_ip, stored_client_port, connectionSocket):
    global retr_command_count
    # print(stored_client_ip)
    # print(stored_client_port)
    # print("made it here 2")
    if stored_client_ip is None or stored_client_port is None:
        return False, "503 Bad sequence of commands.\r\n"
    
    retr_folder = "retr_files"
    if not os.path.exists(retr_folder):
        os.makedirs(retr_folder)

    if not os.path.exists(file_name):
        # connectionSocket.send("550 File not found or access denied.\r\n".encode())
        return False, "550 File not found or access denied.\r\n"
    
    sys.stdout.write("150 File status okay.\r\n")
    connectionSocket.send("150 File status okay.\r\n".encode())
    # print("Made it here 3")
    # time.sleep(.35)
    
    
    try:
        data_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        # data_socket.settimeout(30)
        data_socket.connect((stored_client_ip, int(stored_client_port)))


        with open(file_name, "rb") as file:
            data = file.read(1024)
            while data:
                data_socket.send(data)
                data = file.read(1024)
        data_socket.close()
    except Exception as e:
        return False, "425 Can not open data connection.\r\n"
    # sys.stdout.write("150 File status okay.\r\n")
    
    # retr_command_count += 1

    # new_file_name = os.path.join(retr_folder, f"file{retr_command_count}")

    # shutil.copy(file_name, new_file_name)

    return True, "250 Requested file action completed.\r\n"

if __name__ == "__main__":
    main()