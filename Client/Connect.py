import re

# File used to process the connect input
# sends back the host name, port number, and boolean

def parse_connect(ftp_input):
    connect_command_pattern = r"^(CONNECT)(\s+)([A-Za-z][A-Za-z0-9\-]*(?:\.[A-Za-z][A-Za-z0-9\-]*)*)(\s+)(6553[0-5]|655[0-2][0-9]|65[0-4][0-9]{2}|6[0-4][0-9]{3}|[1-5][0-9]{4}|[1-9][0-9]{0,3}|0)\r\n$"
    match = re.match(connect_command_pattern, ftp_input)

    if re.match(connect_command_pattern, ftp_input):
       host_name = match.group(3)
       port = int(match.group(5))

       return host_name, port, True
    else:
        return "", -1, False

# parse_connect("CONNECT comp431-1sp21.cs.unc.edu 9000\r\n")
# parse_connect("CONNECT comp431-1sp21.cs.unc.edu 09678\r\n")
# parse_connect("CONNECT comp431-1sp21.cs.unc.edu 780000\r\n")

