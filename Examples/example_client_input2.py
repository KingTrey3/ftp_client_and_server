import sys

sys.stdout.write("CONNECT comp431-1sp25b.cs.unc.edu 11571\r\n")
sys.stdout.write("RandomDancing\r\n")
sys.stdout.write("GET Examples/trey.jpeg\r\n")
sys.stdout.write("CONNECT localhost 11571\r\n")
sys.stdout.write("GET Examples/luther.md\r\n")
sys.stdout.write("GET Examples/basic.md\r\n")
sys.stdout.write("GET Examples/notthere.md\r\n")
sys.stdout.write("QUIT\r\n")