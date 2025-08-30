import gradio as gr

def converter(unit,weight):
    #unit=input("enter unit of weight:")
    #weight=float(input("enter weight:"))
    
    if unit == "kg":
        converted_weight = weight/100
        return f"{converted_weight} Quental"
    elif unit == "dhadi":
        converted_weight = (weight*5)/100
        return f"{converted_weight} Quental"
    elif unit == "gm":
        converted_weight = weight/100000
        return f"{converted_weight} Quental"
    elif unit == "pound":
        converted_weight = weight/220.5
        return f"{converted_weight} Quental"
    elif unit == "ton":
        converted_weight = weight*10
        return f"{converted_weight} Quental"
    else:
        print("please Enter data")
demo = gr.Interface(
    fn=converter,
    inputs=[
        gr.Dropdown(choices=["kg", "dhadi", "gm", "pound", "ton"], label="Select Unit"),
        gr.Number(label="Enter Weight")
    ],
    outputs=gr.Textbox(label="Weight in Quental"),
    title="Weight to Kuntal Converter",
    description="Convert weights from kg, gm, pound, ton, or dhadi to Quental."
)

demo.launch()