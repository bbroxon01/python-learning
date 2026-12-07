def split_logs(machines):
    """
Split each machine's log into info.log, warning.log, and error.log.
Args:
machines: dict mapping machine name -> log file name
Returns:
dict {machine: {"INFO": n, "WARNING": n, "ERROR": n}}
"""
    counts = {}

    with open("info.log", "w") as info_log, \
    open("warning.log", "w") as warning_log, \
    open("error.log", "w") as error_log:
        
        for machine, filename in machines.items():
            counts[machine] = {
                "INFO": 0, 
                "WARNING": 0, 
                "ERROR": 0}
            
            with open(filename,"r") as f:
                for line in f:
                    if line.strip() == "":
                        continue
                    
                    if "[INFO]" in line:
                        info_log.write(f"{machine} | {line}")
                        counts[machine]["INFO"] += 1
                    elif "[WARNING]" in line:
                        warning_log.write(f"{machine} | {line}")
                        counts[machine]["WARNING"] += 1
                    elif "[ERROR]" in line:
                        error_log.write(f"{machine} | {line}")
                        counts[machine]["ERROR"] += 1
        return counts
        
level = ["OK"]
def print_report(counts, error_file="error.log"):
    """Print the security status report."""
    print("SECURITY LOG REPORT")
    print("="*40)
    
    for machine, count in counts.items():
        info_count = count['INFO']
        warning_count = count['WARNING']
        error_count = count['ERROR']
        count_total = count['INFO']+count['WARNING']+count['ERROR']
        if error_count >= 2:
            level = "CRITICAL"
        elif error_count < 2 and warning_count or error_count > 1:
            level = "NEEDS ATTENTION"
        else:
            level = "OK"    
        print(f"{machine}: {count_total} entries | INFO {info_count} | WARNING {warning_count} | ERROR {error_count} | Status: {level}")
    print("-"*40)
    
    grand_total = sum(count['INFO']+count['WARNING']+count['ERROR'] for count in counts.values())
    total_info = sum(count['INFO'] for count in counts.values())
    total_warning = sum(count['WARNING'] for count in counts.values())
    total_error = sum(count['ERROR'] for count in counts.values())
    print("Total:" + str(grand_total) + " entries | INFO " + str(total_info) + " | WARNING " + str(total_warning) + " | ERROR " + str(total_error))
    print("Errors (see error.log):")
    with open(error_file,"r") as f:
        for line in f:
            print("  " + line, end="")


# Test cases
with open("server_a.log", "w") as f:
    f.write("2026-10-05 08:01:12 [INFO] User alice logged in\n")
    f.write("2026-10-05 08:03:45 [WARNING] Failed login attempt for user root\n")
    f.write("2026-10-05 08:03:59 [WARNING] Failed login attempt for user root\n")
    f.write("2026-10-05 08:04:10 [ERROR] Account root locked after repeated failures\n")
    f.write("2026-10-05 08:15:30 [INFO] Firewall rules reloaded\n")
    f.write("2026-10-05 09:02:11 [INFO] User alice logged out\n")
with open("server_b.log", "w") as f:
    f.write("2026-10-05 08:00:05 [INFO] System boot complete\n")
    f.write("2026-10-05 08:20:41 [ERROR] Disk encryption service failed to start\n")
    f.write("2026-10-05 08:21:02 [WARNING] Unencrypted volume mounted\n")
    f.write("2026-10-05 08:45:19 [INFO] User bob logged in\n")
    f.write("2026-10-05 09:10:33 [ERROR] Unauthorized access attempt on port 22\n")
    f.write("\n")
    f.write("2026-10-05 09:30:00 [INFO] Backup completed\n")
counts = split_logs({"server_a": "server_a.log", "server_b": "server_b.log"})
print(counts)
# {'server_a': {'INFO': 3, 'WARNING': 2, 'ERROR': 1}, 'server_b': {'INFO': 3,'WARNING': 1, 'ERROR': 2}}
with open("warning.log", "r") as f:
    print(f.read())
# server_a | 2026-10-05 08:03:45 [WARNING] Failed login attempt for user root
# server_a | 2026-10-05 08:03:59 [WARNING] Failed login attempt for user root
# server_b | 2026-10-05 08:21:02 [WARNING] Unencrypted volume mounted
print_report(counts)
# SECURITY LOG REPORT
# ========================================
# server_a: 6 entries | INFO 3 | WARNING 2 | ERROR 1 | Status: NEEDS ATTENTION
# server_b: 6 entries | INFO 3 | WARNING 1 | ERROR 2 | Status: CRITICAL
# ----------------------------------------
# Total: 12 entries | INFO 6 | WARNING 3 | ERROR 3
# Errors (see error.log):
# server_a | 2026-10-05 08:04:10 [ERROR] Account root locked after repeated failures
# server_b | 2026-10-05 08:20:41 [ERROR] Disk encryption service failed to start
# server_b | 2026-10-05 09:10:33 [ERROR] Unauthorized access attempt on port 22