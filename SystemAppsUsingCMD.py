# import subprocess
#
# def list_system_apps():
#     try:
#         # Execute 'wmic' command to list installed applications
#         result = subprocess.run(['wmic', 'product', 'get', 'name'], capture_output=True, text=True)
#         if result.returncode == 0:
#             # Extract application names from the output
#             app_names = result.stdout.split('\n')[1:]
#             # Print the list of installed applications
#             for app_name in app_names:
#                 if app_name.strip():  # Exclude empty lines
#                     print(app_name.strip())
#         else:
#             print("Error executing 'wmic' command.")
#     except Exception as e:
#         print(f"Error listing system apps: {e}")
#
# # Example usage
# if __name__ == "__main__":
#     list_system_apps()


import subprocess

def list_installed_apps_windows():
    result = subprocess.run(['powershell', 'Get-AppxPackage'], capture_output=True, text=True)
    if result.returncode == 0:
        return result.stdout.split('\n')
    else:
        return []

# Example usage
installed_apps = list_installed_apps_windows()
file = open("App list.txt","w")
for app in installed_apps:
    file.write(app)
    file.write("\n")
    print(app)
