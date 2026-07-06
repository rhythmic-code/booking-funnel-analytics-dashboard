"""
Booking Funnel Analytics Dashboard
Run locally or in Google Colab.
"""

import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("booking_sessions_dataset.csv")

print("Rows:", len(df))

search = df["search"].sum()
selection = df["selection"].sum()
checkout = df["checkout"].sum()
payment = df["payment_attempt"].sum()
booking = df["booking"].sum()

print("\nFunnel")
print(f"Search: {search}")
print(f"Selection: {selection}")
print(f"Checkout: {checkout}")
print(f"Payment Attempt: {payment}")
print(f"Booking: {booking}")

def drop(a,b):
    return round((1-b/a)*100,2)

print("\nDrop-offs")
print("Search -> Selection:", drop(search,selection),"%")
print("Selection -> Checkout:", drop(selection,checkout),"%")
print("Checkout -> Payment:", drop(checkout,payment),"%")
print("Payment -> Booking:", drop(payment,booking),"%")

print("\nConversion Rate:", round(booking/search*100,2),"%")

print("\nDevice Conversion")
device = df.groupby("device").agg(
    sessions=("session_id","count"),
    bookings=("booking","sum")
)
device["conversion_%"] = (device["bookings"]/device["sessions"]*100).round(2)
print(device)

print("\nPayment Failure")
pay = df[df.payment_attempt==1].groupby("payment_method").agg(
    attempts=("payment_attempt","count"),
    success=("payment_success","sum")
)
pay["failure_%"]=(100-pay["success"]/pay["attempts"]*100).round(2)
print(pay)

plt.figure(figsize=(8,5))
plt.bar(["Search","Selection","Checkout","Payment","Booking"],
        [search,selection,checkout,payment,booking])
plt.title("Booking Funnel")
plt.ylabel("Sessions")
plt.tight_layout()
plt.show()
