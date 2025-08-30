import os 
value = input('Enter the file path : ')

data_dict = {}
for curr, folder, files in os.walk(value):
    for file in files:
        f_ext = file.split(sep = '.')[-1]
        if f_ext  in data_dict.keys():
            data_dict[f_ext].append(file)
        else:
            data_dict[f_ext] = []
            data_dict[f_ext].append(file)
print(data_dict.keys())
for i in data_dict:
    print(i)
    print(len(data_dict[i]))