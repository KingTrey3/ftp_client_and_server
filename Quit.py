import re
import sys

def parse_ftp_input_quit_command(ftp_input_data):
    quit_command_pattern = r'^(QUIT)\r\n$'

    match = re.match(quit_command_pattern, ftp_input_data, re.IGNORECASE)

    if match:
        sys.stdout.write("200 Command OK.\r\n")
        sys.exit()
    # return "500 Syntax error, command unrecognized.\r\n"