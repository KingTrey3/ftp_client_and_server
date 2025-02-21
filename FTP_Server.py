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


def main():
    serverPort = int(sys.argv[1])
    serverSocket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    serverSocket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    serverSocket.bind(("", serverPort))
    serverSocket.listen(1)
    sys.stdout.write("220 COMP 431 FTP server ready.\r\n")

    valid_user = False
    valid_pass = False
    valid_port_retr = [False, False]

    while True:

        connectionSocket, addr = serverSocket.accept()

        # line = sys.stdin.readline()
        line = connectionSocket.recv(1024).decode()
        if line == '':
            sys.exit()
    
        sys.stdout.write(line)
        Quit.parse_ftp_input_quit_command(line)
        is_valid_quit, reply_quit = Quit.parse_ftp_input_quit_command(line)
        if is_valid_quit == False and reply_quit != "?":
            sys.stdout.write(reply_quit)
            continue

        if valid_user == False:

            is_valid_noop, reply_noop = Noop.parse_ftp_input_noop_command(line)
            is_valid_pass, reply_pass = Pass.parse_ftp_input_pass_command(line)
            is_valid_type, reply_type = Type_code.parse_ftp_input_type_code_command(line)
            is_valid_retr, reply_retr = Retr.parse_ftp_input_retr_command(line)
            is_valid_port, reply_port = Port.parse_ftp_input_port_command(line)
            is_valid_syst, reply_syst = Syst.parse_ftp_input_system_command(line)

            if is_valid_noop or is_valid_pass or is_valid_type or is_valid_retr or is_valid_port or is_valid_syst:
                sys.stdout.write("530 Not logged in.\r\n")
                continue

            is_valid, reply = User.parse_ftp_input_user_command(line)
            
            if is_valid:
                valid_user = True
                sys.stdout.write(reply)
                continue
            else:
                if reply != "?":
                    sys.stdout.write(reply)
                    continue
        
        if not valid_pass:
            is_valid_noop, reply_noop = Noop.parse_ftp_input_noop_command(line)
            is_valid_type, reply_type = Type_code.parse_ftp_input_type_code_command(line)
            is_valid_retr, reply_retr = Retr.parse_ftp_input_retr_command(line)
            is_valid_port, reply_port = Port.parse_ftp_input_port_command(line)
            is_valid_syst, reply_syst = Syst.parse_ftp_input_system_command(line)

            if is_valid_noop or is_valid_type or is_valid_retr or is_valid_port or is_valid_syst:
                sys.stdout.write("530 Not logged in.\r\n")
                continue

            is_valid, reply = User.parse_ftp_input_user_command(line)
            if is_valid:
                valid_user = True
                sys.stdout.write(reply)
                continue
            else:
                if reply != "?":
                    sys.stdout.write(reply)
                    continue
                

            is_valid, reply = Pass.parse_ftp_input_pass_command(line)
            if is_valid:
                valid_pass = True
                sys.stdout.write(reply)
                continue
            else:
                if reply != "?":
                    sys.stdout.write(reply)
                    continue
        
        
        is_valid_noop, reply_noop = Noop.parse_ftp_input_noop_command(line)
        if is_valid_noop and reply_noop != "?":
            sys.stdout.write(reply_noop)
            continue
        if is_valid_noop == False and reply_noop != "?":
            sys.stdout.write(reply_noop)
            continue
        
        is_valid_type, reply_type = Type_code.parse_ftp_input_type_code_command(line)
        if is_valid_type and reply_type != "?":
            sys.stdout.write(reply_type)
            continue
        if is_valid_type == False and reply_type != "?":
            sys.stdout.write(reply_type)
            continue

        is_valid_syst, reply_syst = Syst.parse_ftp_input_system_command(line)
        if is_valid_syst and reply_syst != "?":
            sys.stdout.write(reply_syst)
            continue
        if is_valid_syst == False and reply_syst != "?":
            sys.stdout.write(reply_syst)
            continue

        
        is_valid_port, reply_port = Port.parse_ftp_input_port_command(line)
        if is_valid_port:
            if valid_port_retr == [True, False]:
                sys.stdout.write("503 Bad sequence of commands.\r\n")
                continue
            if valid_port_retr == [False, False]:
                sys.stdout.write(reply_port)
                valid_port_retr[0] = True
            continue
        else:
            if reply_port != "?":
                sys.stdout.write(reply_port)
                continue
        
        is_valid_retr, reply_retr = Retr.parse_ftp_input_retr_command(line)
        if is_valid_retr:
            if valid_port_retr == [False, False]:
                sys.stdout.write("503 Bad sequence of commands.\r\n")
                continue
            if valid_port_retr == [True, False]:
                sys.stdout.write(reply_retr)
                valid_port_retr[1] = True
                valid_port_retr = [False, False]
                continue
        else:
            if reply_retr != "?":
                sys.stdout.write(reply_retr)
                continue

        sys.stdout.write("500 Syntax error, command unrecognized.\r\n")


if __name__ == "__main__":
    main()