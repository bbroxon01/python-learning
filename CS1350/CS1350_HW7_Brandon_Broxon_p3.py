import os
import shutil
def organize(folder):
    """Move files into logs/, data/, pickles/, other/ by extension."""
# YOUR CODE HERE
pass
def create_backup(source_dir, backup_root, label):
    """Copy source_dir to backup_root/backup_<label>; return the new path."""

# YOUR CODE HERE
pass
def verify_backup(source_dir, backup_dir):
    """Return True if every file under source_dir is in backup_dir with the same
size."""
# YOUR CODE HERE
pass
def cleanup_old_backups(backup_root, keep):
    """Delete all but the newest `keep` backups; return sorted names deleted."""
# YOUR CODE HERE
pass
# Test cases
# Start clean so the test can be re-run
for old in ["workspace", "backups"]:
    if os.path.exists(old):
        shutil.rmtree(old)

os.mkdir("workspace")
for name in ["a.log", "b.log", "incidents.csv", "summary.json", "incidents.pkl",
"notes.txt"]:
    with open(os.path.join("workspace", name), "w") as f:
        f.write(f"Test file: {name}\n")

print(organize("workspace"))
# {'logs': ['a.log', 'b.log'], 'data': ['incidents.csv', 'summary.json'],
# 'pickles': ['incidents.pkl'], 'other': ['notes.txt']}

print(sorted(os.listdir("workspace")))
# ['data', 'logs', 'other', 'pickles']
for label in ["2026-10-01", "2026-10-02", "2026-10-03"]:
    path = create_backup("workspace", "backups", label)
    print(os.path.basename(path), verify_backup("workspace", path))
# backup_2026-10-01 True
# backup_2026-10-02 True
# backup_2026-10-03 True

# Damage one backup: verification must now fail
os.remove(os.path.join("backups", "backup_2026-10-03", "logs", "a.log"))
print(verify_backup("workspace", os.path.join("backups", "backup_2026-10-03")))
# False

print(cleanup_old_backups("backups", 2))
# ['backup_2026-10-01']

print(sorted(os.listdir("backups")))
# ['backup_2026-10-02', 'backup_2026-10-03']