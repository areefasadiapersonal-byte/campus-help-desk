# CS-117 Open-Ended Lab: Campus Help Desk
Name: Areefa Sadia | Instructor: Junaid Younas

## 1. Design and why
One simple page with numbered reporting steps and an example message, so students know exactly what to send. Styles are in a separate file. Plain HTML, CSS, SQLite and Python keep it small and easy to explain.

## 2. 200 and 404 requests
![Network panel showing 200 and 404](screenshots/network_200_404.png)

`style.css` loaded with status 200. `missing-logo.png`, left out on purpose, returned 404. A 404 means the server received the request and replied that this one file was not found. A server that was down could not reply at all.

## 3. Data cleaning and query results
| Problem | Decision |
|---|---|
| Spaces around "desktop" | Removed |
| desktop, printer, LAPTOP, active | Capitalised consistently |
| D203 listed twice | Merged into one row (same type and owner) |
| Second D203 had no status | Used "Repair" from the first D203 row |

- Need repair: D203 (Printer, Lab A), D206 (Desktop, Bilal)
- Spare: D205 (Router)
- Count: Desktop 2, Laptop 2, Printer 1, Router 1

## 4. Test cases (storage 1 GB, speed 16 Mbps)
| Input | Predicted | Actual |
|---|---|---|
| 3 files: 100, 200, 300 MB | 600 MB, 300 s, fits, 424 MB left | Same as predicted |
| 1 file: -5, then 950 MB | -5 rejected; 950 MB, 475 s, low-space warning | Same as predicted, 74 MB left |

![Python test runs](screenshots/python_tests.png)

The low-space warning is my own feature. It was added on the `low-space-warning` branch and merged through a Pull Request after a classmate commented.

![Classmate comment](screenshots/pr_comment.png)
![Merged Pull Request](screenshots/pr_merged.png)

## 5. Cloud and virtual machine plan
- Local: the working records and the database.
- Cloud: a view-only backup copy of the records on Google Drive (SaaS).
- Virtual machine: a local Linux VM for practising tools safely. If hosted by a cloud provider it would be IaaS.

| Risk | How to reduce it |
|---|---|
| Wrong people open the shared file | Share view-only with named people, then remove access |
| Cloud unavailable or account locked | Keep a second copy on a USB drive or local disk |
| A mistake in the VM damages the setup | Take a snapshot before experiments |

I shared the fictional `devices_clean.csv` with a classmate as Viewer, then removed the access. Email addresses are hidden.

![Shared as Viewer](screenshots/share_viewer.png)
![Access removed](screenshots/access_removed.png)

## 6. Problem, solution, improvement
Problem: Python was not installed on my laptop, the installers did not work and the C: drive was nearly full. Solution: I used the Windows embeddable Python package on drive D: and ran it by its full path. Improvement: keep free disk space and add a report form that saves problems into the database.

## Optional: page does not open on a classmate's computer
1. Connection: are both computers on the same network?
2. IP: find the host's address with `ipconfig`. The classmate must use http://HOST-IP:8000, because localhost means their own computer.
3. Server: is the Python server still running, and does the firewall allow port 8000?
4. Status: 200 is fine, 404 means a wrong file name or folder, no response means a network or server problem.
