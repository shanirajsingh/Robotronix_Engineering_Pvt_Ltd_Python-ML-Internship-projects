import os

data_dict = {'py_files' : [],
'text_files' : [],
'html_files' : [],
'pyc_files'  : [],
'png_files' : [],
'js_files' : [],
'css_files' : [],
'md_files' : [],
'other_files' : []
}
print(type(data_dict['py_files']))
value = input('Enter the file path : ')

if os.path.exists(value):
    for i,j,k in os.walk(value):
        #print(i,j,k, sep = '---')
        for _ in k:
            if _.endswith(".py"):
                data_dict['py_files'].append(_)
                #print(data_dict['py_files'])

            elif _.endswith(".txt"):
                data_dict['text_files'].append(_)

            elif _.endswith(".html"):
                data_dict['html_files'].append(_)

            elif _.endswith(".pyc"):
                data_dict['pyc_files'].append(_)

            elif _.endswith(".png"):
                data_dict['png_files'].append(_)

            elif _.endswith(".js"):
                data_dict['js_files'].append(_)
 
            elif _.endswith(".css"):
                data_dict['css_files'].append(_)

            elif _.endswith(".md"):
                data_dict['md_files'].append(_)
            else:
                data_dict['other_files'].append(_)

else:
    print('Enter right path')


for category, files in data_dict.items():
    print(category,"\n" +str(len(data_dict[category])))
    if len(list(files)) > 0:
        # if category == "py_files":
        #     print("yes")
        print(f"\n*** {category.replace('_', ' ').title()} ***")
        print(f"No. of {category} = {len(files)}")
        # for file in files:
        #     print(file, end=' ~~~~ ')
        # print()            
            


# prin
# for i in data_dict:
#     print(i, '=========')
#     print(len(data_dict[i]))
#     print(data_dict[i])
#     print('%%%%%%%%%%%%')

# print(data_dict['py_files''py_files'])
