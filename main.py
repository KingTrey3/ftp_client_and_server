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

def main():
    sys.stdout.write("220 COMP 431 FTP server ready.\r\n")

    valid_user = False
    valid_pass = False

    while True:


        try:
            line = sys.stdin.readline()
            print(repr(line))
        
            sys.stdout.write(line)
            

            Quit.parse_ftp_input_quit_command(line)

           

            valid_command = False

            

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

                

                # print(is_valid)
                # print(reply)
                
                if is_valid:
                    valid_user = True
                    sys.stdout.write(reply)
                    continue
                else:
                    sys.stdout.write(reply)
                    continue
            
            if not valid_pass:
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

                is_valid, reply = Pass.parse_ftp_input_pass_command(line)
                if is_valid:
                    valid_pass = True
                    sys.stdout.write(reply)
                    continue

        except EOFError:
            sys.exit()       


if __name__ == "__main__":
    main()