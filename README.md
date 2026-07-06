# 📊 Booking Funnel Analytics Dashboard

An end-to-end Product Analytics project that analyzes user behavior across a travel booking funnel using **Python, SQL, and Business Intelligence concepts**. The project identifies user drop-offs, measures key product metrics, and proposes data-driven product improvements through hypothesis-driven A/B testing.

---

## 🚀 Project Overview

Online booking platforms continuously optimize their conversion funnels to reduce user abandonment and improve revenue. This project simulates over **102,000 booking sessions** and analyzes the customer journey through the following stages:

```
Search
   ↓
Selection
   ↓
Checkout
   ↓
Payment
   ↓
Booking Confirmation
```

The objective is to identify friction points, quantify conversion metrics, and generate actionable product recommendations.

---

## 🛠 Tech Stack

- Python
- Pandas
- Matplotlib
- SQL (queries can be run on the dataset)
- Tableau / Power BI (dashboard-ready dataset)
- Excel

---

## 📂 Dataset

The dataset contains **102,000 simulated booking sessions**.

### Features

| Column | Description |
|---------|-------------|
| session_id | Unique booking session |
| user_id | User identifier |
| date | Session date |
| device | Android / iOS / Web |
| city | User city |
| traffic_source | Organic, Paid, Referral, Direct |
| payment_method | UPI, Card, Wallet, Net Banking |
| booking_value | Booking amount |
| search | Search completed |
| selection | Property selected |
| checkout | Checkout started |
| payment_attempt | Payment initiated |
| payment_success | Payment successful |
| booking | Booking confirmed |

---

# 📈 Funnel Analysis

| Stage | Users |
|--------|-------:|
| Search | 102,000 |
| Selection | 79,678 |
| Checkout | 66,272 |
| Payment Attempt | 40,606 |
| Booking | 37,938 |

---

## 📉 Funnel Drop-Off

| Stage | Drop-off |
|--------|----------:|
| Search → Selection | **21.88%** |
| Selection → Checkout | **16.83%** |
| Checkout → Payment | **38.73%** 🚨 |
| Payment → Booking | **6.57%** |

The **Checkout → Payment** stage represents the largest source of user abandonment, making it the highest-impact area for product optimization.

---

# 📊 Overall Conversion Rate

**37.19%**

Approximately **37 out of every 100 users** successfully complete a booking.

---

# 📱 Device Performance

| Device | Sessions | Bookings | Conversion |
|---------|----------:|----------:|-----------:|
| Android | 50,995 | 18,997 | **37.25%** |
| iOS | 20,429 | 7,618 | **37.29%** |
| Web | 30,576 | 11,323 | **37.03%** |

### Insight

Conversion rates are relatively consistent across all platforms, suggesting that platform-specific UX is unlikely to be the primary driver of conversion differences.

---

# 💳 Payment Performance

| Payment Method | Attempts | Success | Failure Rate |
|----------------|----------:|---------:|-------------:|
| UPI | 18,391 | 17,795 | **3.24%** |
| Wallet | 6,019 | 5,674 | **5.73%** |
| Net Banking | 4,052 | 3,677 | **9.25%** |
| Card | 12,144 | 10,792 | **11.13%** |

### Insight

Card payments have the highest failure rate, while UPI demonstrates the strongest payment reliability.

---

# 📌 Key Product Metrics

- Total Sessions
- Total Bookings
- Booking Conversion Rate
- Funnel Drop-off
- Payment Success Rate
- Device-wise Conversion
- Payment Failure Rate
- Average Booking Value

---

# 🔍 Key Insights

### 1. Checkout is the biggest bottleneck

Nearly **39%** of users abandon the journey before initiating payment.

---

### 2. Payment reliability varies

Card payments fail more than three times as often as UPI.

---

### 3. Device experience is consistent

Android, iOS, and Web all exhibit similar conversion rates, indicating that optimization efforts should focus on the booking flow rather than platform-specific issues.

---

### 4. Payment optimization offers the highest ROI

Improving the Checkout → Payment transition has the greatest potential impact on overall booking conversion.

---

# 🧪 Product Recommendations

## Experiment 1 — Simplify Checkout

**Hypothesis**

Reducing the number of checkout steps will increase payment initiation.

**Primary Metric**

Checkout → Payment Conversion

---

## Experiment 2 — Prioritize Preferred Payment Methods

Display users' preferred payment methods (e.g., UPI) first.

**Primary Metric**

Payment Success Rate

---

## Experiment 3 — Guest Checkout

Allow users to complete bookings without mandatory account creation.

**Primary Metric**

Checkout Completion Rate

---

## Experiment 4 — Increase User Trust

Introduce security badges, refund assurances, and transparent pricing during checkout.

**Primary Metric**

Overall Booking Conversion

---

# 📈 Business Impact

If Checkout → Payment abandonment is reduced by just **10%**, the platform could generate thousands of additional bookings with minimal acquisition cost, directly increasing revenue and improving customer experience.

---

# 📷 Dashboard

The dataset is designed for visualization in **Tableau** or **Power BI**, enabling dashboards with:

- Funnel Chart
- KPI Cards
- Device-wise Conversion
- Payment Failure Analysis
- Traffic Source Performance
- City-wise Booking Distribution
- Daily Conversion Trends

- <img width="590" height="390" alt="image" src="https://github.com/user-attachments/assets/eed9fcf8-9043-4abd-aa26-b430e7d9a337" />
- <img width="590" height="390" alt="image" src="https://github.com/user-attachments/assets/d750d8bf-1c01-432f-8dfa-90114b045a30" />
- <img width="790" height="390" alt="image" src="https://github.com/user-attachments/assets/efe4be99-dc0f-4743-a5c6-ab61564c5041" />
- <img width="988" height="390" alt="image" src="https://github.com/user-attachments/assets/ccc83c0f-cb64-41bb-8f1a-6020f1bdb235" />
- <img width="590" height="390" alt="image" src="https://github.com/user-attachments/assets/85578f96-8f43-4417-999b-62231a5bd793" />





---

# ▶️ How to Run

1. Clone the repository

```bash
git clone https://github.com/yourusername/booking-funnel-analytics-dashboard.git
```

2. Install dependencies

```bash
pip install pandas matplotlib
```

3. Run the analysis

```bash
python booking_funnel_dashboard.py
```

---

# 📁 Project Structure

```
booking-funnel-analytics-dashboard/
│
├── booking_funnel_dashboard.py
├── booking_sessions_dataset.csv
├── README.md
└── dashboard/
```

---

# 🎯 Skills Demonstrated

- Product Analytics
- Funnel Analysis
- SQL
- Data Cleaning
- KPI Development
- Business Intelligence
- Data Visualization
- A/B Test Design
- Product Thinking
- Python (Pandas, Matplotlib)

---

## 👤 Author

**Rhythm Gupta**

