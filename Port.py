import re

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