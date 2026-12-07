import json
import pickle
import os

def load_incidents(csv_file):
    """Return a list of incident dicts read from the CSV file."""
# YOUR CODE HERE
pass
def save_summary(incidents, json_file):
    """Save a summary to a JSON file and return the summary dict."""
# YOUR CODE HERE
pass
def archive(incidents, folder):
    """Pickle all incidents and write one JSON file per machine into folder."""
# YOUR CODE HERE
pass
def load_archive(folder):
    """Return the incident list stored in folder/incidents.pkl."""
# YOUR CODE HERE
pass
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
# [1, 4]
restored = load_archive("archive")
print(restored == incidents)
# True