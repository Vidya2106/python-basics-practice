
import data

names = ["VIDYA", "Alex", "David", "Alex"]
sales = [1000, 2000, 3000, 1500]

print("Cleaned Name:", data.clean_text(names[0]))

print("Total Sales:", data.calculate_total(sales))

print("Number of Records:", data.count_records(sales))

print("Unique Names:", data.remove_duplicates(names))

print("Highest Sales:", data.find_max(sales))

print("Is Sales Data Empty:", data.check_empty(sales))

print("Lowercase Name:", data.convert_lowercase("VIDYA"))

print("Lowest Sales:", data.find_min(sales))
