def ask_positive(message):
    """Keep asking until the user types a number above zero."""
    while True:
        try:
            value = float(input(message))
            if value > 0:
                return value
            print("Value must be greater than zero.")
        except ValueError:
            print("Please type a number.")


count = ask_positive("Number of files: ")
while count != int(count):
    print("Number of files must be a whole number.")
    count = ask_positive("Number of files: ")

total_mb = 0
for i in range(int(count)):
    total_mb += ask_positive(f"Size of file {i + 1} in MB: ")

storage_mb = ask_positive("Available storage in GB: ") * 1024
speed = ask_positive("Speed in Mbps: ")

seconds = (total_mb * 8) / speed
free_mb = storage_mb - total_mb

print(f"Total size: {total_mb:.2f} MB")
print(f"Estimated time: {seconds:.2f} seconds")

if free_mb < 0:
    print(f"The backup does NOT fit. You need {-free_mb:.2f} MB more.")
elif free_mb < storage_mb * 0.10:
    print(f"The backup fits. WARNING: low space, only {free_mb:.2f} MB left.")
else:
    print(f"The backup fits. {free_mb:.2f} MB left.")