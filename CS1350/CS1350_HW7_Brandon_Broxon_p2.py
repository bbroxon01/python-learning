import json
import pickle
import os

def load_incidents(csv_file):
    #"""Return a list of incident dicts read from the CSV file."""
    incidents = []
    with open(csv_file) as f:
        next(f, None)  # Skip the CSV header.
        for line in f:
            id, machine, severity, description = line.strip().split(",")
            incidents.append({"id": int(id), "machine": machine, "severity": severity, "description": description})
    return incidents
by_machine = {}
by_severity = {}
high_ids = []
def save_summary(incidents, json_file):
    #"""Save a summary to a JSON file and return the summary dict."""
    print("Save Summary")
    print("="*40)
    for incident in incidents:
        machine = incident["machine"]
        severity = incident["severity"]
        if machine not in by_machine:
            by_machine[machine] = 0
        by_machine[machine] += 1
        if severity == "high":
            high_ids.append(incident["id"])
            by_severity["high"] = 0
            by_severity["high"] += 1
        if severity == "medium":
            by_severity["medium"] = 0
            by_severity["medium"] += 1
        if severity == "low":
            by_severity["low"] = 0
            by_severity["low"] += 1

    summary = {
        "total": len(incidents),
        "by_machine": by_machine,
        "by_severity": by_severity,
        "high_ids": high_ids,
    }
    with open(json_file, "w") as f:
        json.dump(summary, f, indent=2)
    return summary
    
def archive(incidents, folder):
    """Pickle all incidents and write one JSON file per machine into folder."""
    if not os.path.exists(folder):
        os.makedirs(folder)
    filenames = ["incidents.pkl"]
    with open(os.path.join(folder, "incidents.pkl"), "wb") as f:
        pickle.dump(incidents, f)

    for machine in by_machine:
        filename = f"{machine}.json"
        with open(os.path.join(folder, filename), "w") as f:
            json.dump(by_machine[machine], f)
        filenames.append(filename)
    return filenames
def load_archive(folder):
    """Return the incident list stored in folder/incidents.pkl."""
    with open(os.path.join(folder, "incidents.pkl"), "rb") as f:
        return pickle.load(f)
# Test cases
with open("incidents.csv", "w") as f:
    f.write("id,machine,severity,description\n")
    f.write("1,server_a,high,Account root locked\n")
    f.write("2,server_b,high,Disk encryption failed\n")
    f.write("3,server_b,low,Unencrypted volume mounted\n")
    f.write("4,server_a,medium,Repeated failed logins\n")
    f.write("5,server_b,high,Unauthorized access on port 22\n")
incidents = load_incidents("incidents.csv")
print(len(incidents))
# 5
print(incidents[0])
# {'id': 1, 'machine': 'server_a', 'severity': 'high', 'description': 'Account root locked'}
summary = save_summary(incidents, "summary.json")
print(summary)
# {'total': 5, 'by_machine': {'server_a': 2, 'server_b': 3},
# 'by_severity': {'high': 3, 'low': 1, 'medium': 1}, 'high_ids': [1, 2, 5]}
with open("summary.json", "r") as f:
    print(json.load(f) == summary)
# True
print(archive(incidents, "archive"))
# ['incidents.pkl', 'server_a.json', 'server_b.json']

with open(os.path.join("archive", "server_a.json"), "r") as f:
    print([item["id"] for item in json.load(f)])
    #error in code - does not print correct list because id number is not in summary,
    #only quantity is stored
# [1, 4]
restored = load_archive("archive")
print(restored == incidents)
# True