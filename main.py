# txt_data = "I'm Nguyen Huu Khang"
# #file_path = "cardikhang.txt "
file_path = "C:\\CardiKhang\\UEL\\KHGT\\Làm thế nào để vận dụng kĩ năng này.txt"
# with open(file=file_path, mode="w") as file:
#     file.write(txt_data)
#     print(f"The txt file {file_path}
# try:
#     with open(file=file_path, mode="x") as file:
#         file.write(txt_data)
#         print(f"The txt file {file_path} has been created")
# except FileExistsError:
#     print(f"The file {file_path} already exists")




# try:
#     with open(file=file_path, mode="a") as file:
#         file.write("\n"+ txt_data)
#         print(f"The txt file {file_path} has been created")
# except FileExistsError:
#     print(f"The file {file_path} already exists")



# employees = ["Khang", "Cardi", "Huu", "Nguyen"]
# try:
#     with open(file=file_path, mode="a") as file:
#         for employee in employees:
#             file.write(employee + "\n")
#         print(f"The txt file {file_path} has been created")
# except FileExistsError:
#     print(f"The file {file_path} already exists")


# import json
# employee = {"name": "Khang",
#             "age":19,
#             "job": "student"}
# try:
#     with open(file=file_path, mode="a") as file:
#         json.dump(employee, file)
#         print(f"The json file {file_path} has been created")
# except FileExistsError:
#     print(f"The file {file_path} already exists")


import csv
employees = [["Name", "Job", "Age"],
             ['Khang', "Cook", 19],
             ["Huu", "Doctor", 20],
             ["Nguyen", "Janitor", 21]]
try:
    with open(file=file_path, mode="w") as file:
        write = csv.writer(file)
        for row in employees:
            write.writerow(row)
        print(f"The csv file {file_path} has been created")
except FileExistsError:
    print(f"The file {file_path} already exists")
