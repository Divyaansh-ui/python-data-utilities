# Help a user to read messy file and sort the data and save the cleaned records in a new file.

import csv 
def clean_customer_data(input_file,output_file):
    cleaned_count=0
    with open(input_file, mode='r', encoding='utf-8') as infile:
        reader=csv.DictReader(infile)
        fieldnames=reader.fieldnames
        with open (output_file, mode='w', encoding='utf-8', newline='') as outfile:
            writer=csv.DictWriter(outfile, fieldnames=fieldnames)
            writer.writeheader()
            for row in reader:
                cleaned_row={key: value.strip() for key, value in row.items()}
                writer.writerow(cleaned_row)
                cleaned_count+=1
    print(f"Cleaned {cleaned_count} records and saved to {output_file}")

