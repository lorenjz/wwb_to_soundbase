import tkinter as tk
from tkinter import filedialog
import csv
import os

def open_csv_file():
    """Opens a file dialog to select a CSV file and prints its contents."""
    # Create a Tkinter root window but hide it
    root = tk.Tk()
    root.withdraw() 

    # Open the file dialog, filtering for CSV files
    file_path = filedialog.askopenfilename(
        title="Select CSV File",
        filetypes=[("CSV Files", "*.csv"), ("All Files", "*.*")]
    )
    myrows = []
    models = []
    directory_path = os.path.dirname(file_path)
    if file_path:  # Proceed only if a file was selected
        try:
            with open(file_path, 'r', newline='') as csv_file:
                csv_reader = csv.reader(csv_file)
                print(f"Contents of '{file_path}':")
                #print(f"File length is:  {len(csv_reader)}")
                for row in csv_reader:

                    index = 3  # This is out of range, as valid indices are 0, 1, 2

                    if index < len(row):
                        if "MHz" in row[4]:
                            
                            #print(row)
                            myrows.append(row)
                   


                #print(f"The rows are: {myrows}")
        except Exception as e:
            print(f"Error reading file: {e}")
    else:
        print("No file selected.")

    for chnl in myrows:
        if chnl[0] not in models:
            models.append(chnl[0])
            print(f"Model is: {chnl[0]}")
    modlen = len(models)
    for i in range(modlen):
        modelfile = []
        for freqs in myrows:
            if models[i] in freqs[0]:
                nxtline = freqs[4]
                modelfile.append(nxtline)

        #modelfile = [s.replace('', '\n') for s in modelfile]

        #print(f"i is:  {i} and {models[i]} file is:  {modelfile}")
        new_model = models[i].replace("/", "_")
        outputfile = directory_path + "/" + new_model + ".csv"
        
        print(f"Output File string is:  {outputfile}")
        with open(outputfile, 'w') as file:
            
            for myrow in modelfile:
                #print(myrow)

                separator = ","
                my_string = separator.join(str(item) for item in myrow)
                
                new_string = my_string.replace(",", "")
                # Write all rows at once using writerows()
                print(new_string)
                file.write(new_string +"\n")
                
        

# Call the function to open the file dialog
open_csv_file()
