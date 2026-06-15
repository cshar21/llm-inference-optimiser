# Pre-Delinquency Risk Monitoring Dashboard

## Project Overview

The Pre-Delinquency Risk Monitoring Dashboard is a professional, enterprise-grade banking interface designed to help analysts detect early signs of financial stress in customers. The system predicts the likelihood of delinquency before a missed payment occurs and suggests proactive, empathetic interventions.

This project focuses on providing a clear, explainable, and analyst-friendly interface for monitoring customer risk, reviewing alerts, and executing interventions.

---

## Key Objectives

- Detect early financial stress signals
- Predict risk of delinquency before missed payments
- Provide explainable risk insights
- Suggest proactive interventions
- Deliver a production-style banking dashboard UI

---

## Target Users

- Bank Risk Analysts
- Collections Managers
- Compliance Officers

---

## Tech Stack

### Frontend

- React + TypeScript
- Vite
- Tailwind CSS
- Framer Motion
- Lucide React Icons
- Recharts
- React Router

### Backend (Planned Integration)

- Node.js + Express
- REST APIs

### Intelligence Layer

- Python ML engine
- XGBoost / LightGBM
- SHAP for explainability

### Database

- PostgreSQL

---

## System Architecture

1. Presentation Layer
   - React dashboard
   - Charts and tables
   - Analyst actions

2. API Layer
   - Node.js Express API
   - Authentication and RBAC
   - Risk and alert endpoints

3. Intelligence Layer
   - Feature engineering engine
   - ML risk prediction model
   - Explainability engine

4. Data Layer
   - PostgreSQL database
   - Customers, accounts, transactions, risk scores, alerts, interventions

<img width="1122" height="864" alt="ArchitectureDiagram" src="https://github.com/user-attachments/assets/56faf10d-38d1-47b6-bfbe-19d44c65c041" />

---

## Core Features

- Portfolio risk overview
- High-risk customer detection
- Explainable risk scoring
- Alert generation
- Intervention recommendation and approval
- Multi-page analyst dashboard

---

## Folder Structure

```
PRE-DELINQUENCY RISK DASHBOARD
│
├── public
│   └── favicon.ico
│
├── src
│   ├── app
│   │   ├── components
│   │   │   ├── shared
│   │   │   │   └── ImageWithFallback.tsx
│   │   │   └── ui
│   │   │       ├── KPICard.tsx
│   │   │       ├── Layout.tsx
│   │   │       └── RiskBadge.tsx
│   │   │
│   │   ├── data
│   │   │   └── mockData.ts
│   │   │
│   │   ├── pages
│   │   │   ├── Alerts.tsx
│   │   │   ├── CustomerDetail.tsx
│   │   │   ├── Customers.tsx
│   │   │   ├── Dashboard.tsx
│   │   │   ├── Interventions.tsx
│   │   │   ├── Reports.tsx
│   │   │   └── Settings.tsx
│   │   │
│   │   ├── App.tsx
│   │   └── routes.tsx
│   │
│   ├── styles
│   │   ├── fonts.css
│   │   ├── index.css
│   │   ├── tailwind.css
│   │   └── theme.css
│   │
│   └── main.tsx
│
├── index.html
├── package.json
├── pnpm-lock.yaml
├── postcss.config.mjs
├── vite.config.ts
└── README.md
```

---

## Flowchart Diagram (System Logic)

<img width="1029" height="1882" alt="flowchart" src="https://github.com/user-attachments/assets/9fefe514-0b98-456f-be4f-20c13a972af0" />

---

## Sequence Diagram (End-to-End Flow)

<img width="1280" height="1334" alt="SeqenceDiagram" src="https://github.com/user-attachments/assets/da83734a-6021-45b0-9549-85ee3014cd57" />

---

## ER Diagram (Database)

<img width="2005" height="1452" alt="ER-diagram" src="https://github.com/user-attachments/assets/7966ba1e-8f94-4373-ba02-1ada9d490fbb" />

---

## Relational Database Schema (SQL)

```
customers (
    customer_id VARCHAR PRIMARY KEY,
    name TEXT,
    email TEXT,
    phone TEXT,
    risk_profile TEXT
);

accounts (
    account_id VARCHAR PRIMARY KEY,
    customer_id VARCHAR REFERENCES customers(customer_id),
    balance NUMERIC,
    account_type TEXT
);

transactions (
    transaction_id VARCHAR PRIMARY KEY,
    account_id VARCHAR REFERENCES accounts(account_id),
    amount NUMERIC,
    category TEXT,
    timestamp TIMESTAMP
);

alerts (
    alert_id VARCHAR PRIMARY KEY,
    customer_id VARCHAR REFERENCES customers(customer_id),
    alert_type TEXT,
    risk_level TEXT,
    status TEXT,
    created_at TIMESTAMP
);

interventions (
    intervention_id VARCHAR PRIMARY KEY,
    customer_id VARCHAR REFERENCES customers(customer_id),
    action TEXT,
    status TEXT,
    created_at TIMESTAMP
);

```

---

## File-by-File Explanation

### public/

**favicon.ico**

- Browser tab icon
- Branding for the dashboard

---

### src/main.tsx

- Application entry point
- Mounts React app into the DOM
- Wraps the app with required providers

---

### src/app/App.tsx

- Root application component
- Connects routing to the layout

---

### src/app/routes.tsx

- Central routing configuration
- Defines all application routes:
  - /dashboard
  - /customers
  - /customers/:id
  - /alerts
  - /interventions
  - /reports
  - /settings

---

### src/app/components/ui/

#### KPICard.tsx

- Reusable KPI card component
- Displays key metrics such as:
  - Total customers
  - High-risk customers
  - Interventions triggered

#### Layout.tsx

- Main dashboard layout
- Contains:
  - Sidebar navigation
  - Top navbar
  - Page content container

#### RiskBadge.tsx

- Visual risk indicator
- Color-coded labels:
  - Green: Low risk
  - Amber: Medium risk
  - Red: High risk

---

### src/app/components/shared/

#### ImageWithFallback.tsx

- Image component with fallback handling
- Prevents UI breakage if image fails to load

---

### src/app/data/

#### mockData.ts

- Contains synthetic banking data
- Includes:
  - Customers
  - Risk scores
  - Alerts
  - Interventions

- Used for demo and development without real data

---

### src/app/pages/

#### Dashboard.tsx

- Main landing page
- Shows:
  - KPI cards
  - Risk distribution chart
  - Risk trend chart
  - High-risk customer table

#### Customers.tsx

- Customer listing page
- Displays all monitored customers

#### CustomerDetail.tsx

- Detailed view for a single customer
- Shows:
  - Risk score
  - Financial stress signals
  - Risk explanation
  - Transaction trends
  - Suggested intervention

#### Alerts.tsx

- Displays generated risk alerts
- Includes:
  - Alert type
  - Risk level
  - Status

#### Interventions.tsx

- Shows suggested and approved interventions
- Allows analyst actions

#### Reports.tsx

- Portfolio-level risk reports
- Historical performance metrics

#### Settings.tsx

- System configuration page
- Analyst preferences and settings

---

### src/styles/

#### fonts.css

- Custom font definitions

#### index.css

- Global styles
- Base resets and typography

#### tailwind.css

- Tailwind CSS imports
- Utility-first styling setup

#### theme.css

- Banking-themed color system
- Dark professional palette

---

### Root Configuration Files

#### index.html

- HTML entry file
- Loads React app

#### package.json

- Project dependencies
- Scripts for dev and build

#### pnpm-lock.yaml

- Dependency lock file
- Ensures consistent installs

#### postcss.config.mjs

- PostCSS configuration
- Required for Tailwind

#### vite.config.ts

- Vite build configuration

---

## How to Run Locally

### Prerequisites

- Node.js v18+
- pnpm

### Steps

1. Install dependencies

```
pnpm install
```

2. Start development server

```
pnpm run dev
```

3. Open in browser

```
http://localhost:5173
```

---

## Future Enhancements

- Real-time streaming transaction ingestion
- ML model integration via API
- Role-based authentication
- Multi-tenant banking environment
- Email/SMS intervention simulation

##
