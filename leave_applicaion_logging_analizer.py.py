import os

log_file_path = "/home/dell/Desktop/vs code projects/leave_application_loggingfile.log"

if not os.path.exists(log_file_path):
    print(f"Error: Log file '{log_file_path}' not found.")
else:
    log_dict = {}
    flag = 0
    f = open("/home/dell/Desktop/vs code projects/leave_application_loggingfile.log", "r")
    li = (f.readlines())
    for i in li:
        if i.endswith('\n'):
            li1 = (i.split())
            for j in li1:
                if j.endswith('@gmail.com'):
                    flag +=1
                    log_dict.setdefault(j, [0, 0, 0]) 
                    try:                  
                        index = li1.index(j) 
                        status = (li1[index+2])
                        if status =='loginSuccessfully':
                            log_dict[j][0]+=1
                        elif status =='EmailSendSuccessfully':
                            log_dict[j][1]+=1                       
                        elif status.startswith('Loginfailed'):
                            log_dict[j][2]+=1                        
                    except IndexError:
                        continue  
                if j == 'ERROR':
                    index = li1.index(j)
                    log_dict.setdefault(li1[index+2], [0, 0, 0]) 
                    status = (li1[index+4])
                    # print(li1[index+2])
                    # print(status)
                    # print(dict)
                    if status.startswith('Loginfailed'):
                        log_dict[li1[index+2]][2]+=1    

if flag == 0 :
    print("Email Not Found")

else:
    print("\n--- Email Log Summary ---\n")
    for i in log_dict.keys():
        print(f"Email Id - '{i}'")
        print("-" * 40)
        print(f"     Login Successfully - {log_dict[i][0]} times")
        print(f"      Login Failed      - {log_dict[i][2]} times")
        print(f"Email Send Successfully - {log_dict[i][1]} times")
        print("-" * 40)


