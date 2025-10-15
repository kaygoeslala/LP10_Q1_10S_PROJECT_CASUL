
from js import document
from pyscript import display

def create_order(e):
    # Prevent form from submitting and reloading the page
    if hasattr(e, 'preventDefault'):
        e.preventDefault()
    # Get input values
    try:
        item1 = document.getElementById("item1")
        item2 = document.getElementById("item2")
        item3 = document.getElementById("item3")
        item4 = document.getElementById("item4")
        item5 = document.getElementById("item5")
    except Exception as ex:
        display(f"Error: {ex}", target="show")
        return

    total = 0
    for item in [item1, item2, item3, item4, item5]:
        try:
            if item and item.checked:
                total += float(item.value)
        except Exception as ex:
            display(f"Error: {ex}", target="show")

    try:
        customer_name = document.getElementById("customer").value
        customer_address = document.getElementById("address").value
        contact_number = document.getElementById("contact_number").value
    except Exception as ex:
        display(f"Error: {ex}", target="show")
        return

    display(f"Order for: {customer_name}", target="order_output1")
    display(f"Address: {customer_address}", target="order_output2")
    display(f"Contact number: {contact_number}", target="order_output3")
    display(f"Total: ₱ {total:.2f}", target="show")

