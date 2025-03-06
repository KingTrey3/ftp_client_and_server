import re
import sys
import socket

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