# Step 4: Move image files from input folder to output folder
# Import standard library modules for interacting with files and folders
import os
import shutil

# Store the paths of the input and output folders in variables
input_folder = "./input"
output_folder = "./output"

# Read all the filenames inside the input folder
files_in_input = os.listdir(input_folder)

# Initialize a counter to keep track of the number of moved images
images_moved_count = 0

# Print a header message to show the scan is starting
print("Scanning input folder and moving images:")

# Loop through each filename in the list
for filename in files_in_input:
    # Convert the filename to lowercase to handle both lowercase and uppercase extensions
    filename_lower = filename.lower()
    
    # Check if the file ends with .jpg, .jpeg, or .png
    if filename_lower.endswith(".jpg") or filename_lower.endswith(".jpeg") or filename_lower.endswith(".png"):
        # Construct the full paths for the source file and destination folder
        # os.path.join() joins the folder path and the filename correctly on any operating system
        source_path = os.path.join(input_folder, filename)
        destination_path = os.path.join(output_folder, filename)
        
        # Print that we are moving the image file
        print("Moving: " + filename)
        
        # Use shutil.move() to move the file from the source path to the destination path
        shutil.move(source_path, destination_path)
        
        # Add 1 to our counter
        images_moved_count = images_moved_count + 1
    else:
        # If it is not an image, print that we are skipping it
        print("Skipping: " + filename)

# Print final task completion summary
print("-------------------------")
print("Task Completed Successfully!")
print("Total Images Moved: " + str(images_moved_count))
