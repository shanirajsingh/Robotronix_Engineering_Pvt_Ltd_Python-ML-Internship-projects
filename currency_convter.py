import requests
import gradio as gr

def get_currency_rates(selected_currency,amount):
    url = f"https://open.er-api.com/v6/latest/{selected_currency}"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        # print(data)
        rates = data.get("rates", '')
        #print(rates.get('INR')*amount)
        return(f"{amount} {selected_currency} = {rates.get('INR')*amount} INR")
        
        """for currency, rate in rates.items():
            #print(f"1 {selected_currency} = {rate} {currency}")
            
            if selected_currency == "USD" and currency == "INR":
                return(f"{amount} {selected_currency} = {rate*amount} {currency}")

            if selected_currency == "JPY" and currency == "INR":
                return(f"{amount} {selected_currency} = {rate*amount} {currency}")

            if selected_currency == "KWD" and currency == "INR":
                return(f"{amount} {selected_currency} = {rate*amount} {currency}")

            if selected_currency == "EUR" and currency == "INR":
                return(f"{amount} {selected_currency} = {rate*amount} {currency}")

            if selected_currency == "AUD" and currency == "INR":
                return(f"{amount} {selected_currency} = {rate*amount} {currency}")

            if selected_currency == "CAD" and currency == "INR":
                return(f"{amount} {selected_currency} = {rate*amount} {currency}")

            if selected_currency == "SGD" and currency == "INR":
                return(f"{amount} {selected_currency} = {rate*amount} {currency}")

            if selected_currency == "HKD" and currency == "INR":
                return(f"{amount} {selected_currency} = {rate*amount} {currency}")

            if selected_currency == "NZD" and currency == "INR":
                return(f"{amount} {selected_currency} = {rate*amount} {currency}")

            if selected_currency == "CNY" and currency == "INR":
                return(f"{amount} {selected_currency} = {rate*amount} {currency}")"""
        
    else:
        print(f"Failed to fetch data: {response.status_code}")

demo = gr.Interface(
    fn = get_currency_rates,
    inputs=[
        gr.Dropdown(choices=["USD", "JPY", "KWD", "EUR", "AUD","CAD","SGD","HKD","NZD","CNY",], label="Select Currency"),
        gr.Number(label="Enter Amount")
    ],
    outputs=gr.Textbox(label="Selected Currency to INR"),
    title="Currency Converter",
)

demo.launch()
