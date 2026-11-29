import streamlit as st
from datetime import date

st.set_page_config(page_title="Invoice Generator", page_icon="🧾")

st.title("🧾 Simple Invoice Generator")

# Customer details
st.header("Customer Details")

customer_name = st.text_input("Customer Name")
customer_email = st.text_input("Customer Email")
customer_phone = st.text_input("Customer Phone")

# Product details
st.header("Product Details")

product_name = st.text_input("Product Name")
quantity = st.number_input("Quantity", min_value=1, value=1, step=1)
price = st.number_input("Price per Item (₹)", min_value=0.0, value=0.0, step=0.01)

# Calculate total
total = quantity * price

st.write("### Total Amount")
st.write(f"**₹{total:.2f}**")

# Generate invoice
if st.button("Generate Invoice"):

    if customer_name == "" or product_name == "":
        st.error("Please enter customer and product details.")
    else:
        st.success("Invoice generated successfully!")

        st.divider()

        st.subheader("INVOICE")

        st.write(f"**Date:** {date.today()}")
        st.write(f"**Customer:** {customer_name}")
        st.write(f"**Email:** {customer_email}")
        st.write(f"**Phone:** {customer_phone}")

        st.divider()

        st.write(f"**Product:** {product_name}")
        st.write(f"**Quantity:** {quantity}")
        st.write(f"**Price per Item:** ₹{price:.2f}")

        st.divider()

        st.subheader(f"Total Amount: ₹{total:.2f}")