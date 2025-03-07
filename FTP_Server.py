import fileinput
import sys
import User
import Noop
import Quit
import Pass
import Retr
import Syst
import Type_code
import Port
import socket

# Main sequence of the ftp sever that checks for valid command orderings 
# todo, open socket for port / retr command


def main():

    Retr.retr_command_count = 0 # this should fix the problem with 4 files instead of 2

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
            
            is_valid_quit, reply_quit = Quit.parse_ftp_input_quit_command(line)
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

                is_valid_noop, reply_noop = Noop.parse_ftp_input_noop_command(line)
                is_valid_pass, reply_pass = Pass.parse_ftp_input_pass_command(line)
                is_valid_type, reply_type = Type_code.parse_ftp_input_type_code_command(line)
                is_valid_retr, reply_retr = Retr.parse_ftp_input_retr_command(line, valid_port_retr, stored_client_ip, stored_client_port, connectionSocket)
                is_valid_port, reply_port, stored_client_ip, stored_client_port = Port.parse_ftp_input_port_command(line)
                is_valid_syst, reply_syst = Syst.parse_ftp_input_system_command(line)

                if is_valid_noop or is_valid_pass or is_valid_type or is_valid_retr or is_valid_port or is_valid_syst:
                    sys.stdout.write("530 Not logged in.\r\n")
                    connectionSocket.send("530 Not logged in.\r\n".encode())
                    continue

                is_valid, reply = User.parse_ftp_input_user_command(line)
            
                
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
                is_valid_noop, reply_noop = Noop.parse_ftp_input_noop_command(line)
                is_valid_type, reply_type = Type_code.parse_ftp_input_type_code_command(line)
                is_valid_retr, reply_retr = Retr.parse_ftp_input_retr_command(line, valid_port_retr, stored_client_ip, stored_client_port, connectionSocket)
                is_valid_port, reply_port, stored_client_ip, stored_client_port = Port.parse_ftp_input_port_command(line)
                is_valid_syst, reply_syst = Syst.parse_ftp_input_system_command(line)

                if is_valid_noop or is_valid_type or is_valid_retr or is_valid_port or is_valid_syst:
                    sys.stdout.write("530 Not logged in.\r\n")
                    valid_user = False
                    continue

                is_valid, reply = User.parse_ftp_input_user_command(line)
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
                    

                is_valid, reply = Pass.parse_ftp_input_pass_command(line)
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
            
            
            is_valid_noop, reply_noop = Noop.parse_ftp_input_noop_command(line)
            if is_valid_noop and reply_noop != "?":
                sys.stdout.write(reply_noop)
                connectionSocket.send(reply_noop.encode())
                continue
            if is_valid_noop == False and reply_noop != "?":
                sys.stdout.write(reply_noop)
                connectionSocket.send(reply_noop.encode())
                continue
            
            is_valid_type, reply_type = Type_code.parse_ftp_input_type_code_command(line)
            if is_valid_type and reply_type != "?":
                sys.stdout.write(reply_type)
                connectionSocket.send(reply_type.encode())
                continue
            if is_valid_type == False and reply_type != "?":
                sys.stdout.write(reply_type)
                connectionSocket.send(reply_type.encode())
                continue

            is_valid_syst, reply_syst = Syst.parse_ftp_input_system_command(line)
            if is_valid_syst and reply_syst != "?":
                sys.stdout.write(reply_syst)
                connectionSocket.send(reply_syst.encode())
                continue
            if is_valid_syst == False and reply_syst != "?":
                sys.stdout.write(reply_syst)
                connectionSocket.send(reply_type.encode())
                continue

            
            is_valid_port, reply_port, stored_client_ip, stored_client_port = Port.parse_ftp_input_port_command(line)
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
                  
            is_valid_retr, reply_retr = Retr.parse_ftp_input_retr_command(line, valid_port_retr, new_client_ip, new_stored_client_port, connectionSocket)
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


if __name__ == "__main__":
    main()