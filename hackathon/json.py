import json
import csv

def json_to_csv(json_filename, csv_filename):
    try:
        with open(json_filename, 'r', encoding='utf-8') as json_file:
            data = json.load(json_file)

        with open(csv_filename, 'w', encoding='utf-8', newline='') as csv_file:
            if isinstance(data, list) and data:  # Check for non-empty list
                # Use the keys from the *first* item in the list as headers:
                fieldnames = list(data[0].keys())
                writer = csv.DictWriter(csv_file, fieldnames=fieldnames, restval="")
                writer.writeheader()

                for item in data:
                    writer.writerow(item)

            elif isinstance(data, dict):
                fieldnames = list(data.keys())  # Use keys from the dictionary
                writer = csv.DictWriter(csv_file, fieldnames=fieldnames, restval="")
                writer.writeheader()
                writer.writerow(data)

            elif isinstance(data, list) and not data: # handles empty list
                print("JSON data is an empty list. No CSV file will be generated.")
                return # Exits the function to prevent errors

            else:
                print("JSON data is not a list or dictionary.")

    except FileNotFoundError:
        print(f"Error: File '{json_filename}' not found.")
    except json.JSONDecodeError:
        print(f"Error: Invalid JSON format in '{json_filename}'.")
    except Exception as e:
        print(f"An error occurred: {e}")


# Example usage:
json_to_csv("C:\\Users\\rosha\\projects\\CODILATERAL\\hackathon\\data_set\\ipc.json", "ipc_rev_sections.csv")