import re
import os
import shutil
import sys

retr_command_count = 0

def parse_ftp_input_retr_command(ftp_input_data, valid_order):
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
            return retr_file_process(new_file_name)
        if re.match(invalid_param_pattern, ftp_input_data):
            return False, "501 Syntax error in parameter.\r\n"
        else:
            return False, "?"
    else:
        return False, "?"

def retr_file_process(file_name):
    global retr_command_count

    retr_folder = "retr_files"
    if not os.path.exists(retr_folder):
        os.makedirs(retr_folder)

    if not os.path.exists(file_name):
        return False, "550 File not found or access denied.\r\n"
    
    # sys.stdout.write("150 File status okay.\r\n")
    
    retr_command_count += 1

    new_file_name = os.path.join(retr_folder, f"file{retr_command_count}")

    shutil.copy(file_name, new_file_name)

    return True, "150 File status okay.\r\n250 Requested file action completed.\r\n"