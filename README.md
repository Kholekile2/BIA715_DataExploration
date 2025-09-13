# BIA715 Data Exploration - Car Price Prediction Dashboard

A comprehensive Streamlit web application for exploring and analyzing car price data using Google BigQuery.

## 🚗 Project Overview

This interactive dashboard provides insights into car pricing trends through various analytical perspectives:

- **Brand Analysis** - Compare average prices across different car manufacturers
- **Mileage vs Price** - Analyze how vehicle mileage affects pricing
- **Year vs Price** - Explore price trends based on vehicle age
- **Fuel Type & Transmission** - Examine pricing differences by fuel type and transmission
- **Model Analysis** - Identify which car models command higher prices

## 🛠️ Technology Stack

- **Frontend**: Streamlit
- **Data Processing**: Pandas
- **Visualization**: Plotly Express
- **Database**: Google BigQuery
- **Image Processing**: Pillow (PIL)
- **Authentication**: Custom session-based login system

## 📊 Data Source

The application connects to a Google BigQuery dataset containing car price prediction data with the following structure:
- **Project**: `bia712-470518`
- **Dataset**: `CarPricePredictionDataset`
- **Table**: `CarPricePredictionDatasetTable`
- **Records**: 1000+ car entries with 8 data columns

## 🚀 Features

### Authentication System
- User registration and login functionality
- Session-based state management
- Secure access to dashboard features

### Interactive Analytics
- **Home Dashboard**: User profile management and announcements
- **Explore Page**: Navigation hub for all analysis features
- **Dynamic Visualizations**: Interactive charts and graphs
- **Real-time Data**: Direct BigQuery integration for live data analysis

### Multi-page Architecture
- Organized page structure with intuitive navigation
- Responsive design with wide layout support
- Consistent branding and user experience

## 📁 Project Structure

```
├── Sign_In.py                          # Main application entry point
├── Car.jpg                             # Application logo/header image
├── images/                             # Static image assets
│   ├── CarPrices.jpg
│   └── Cars.jpg
├── pages/                              # Streamlit pages
│   ├── 1_Home.py                       # User dashboard and profile
│   ├── 2_Explore.py                    # Navigation and overview
│   ├── 3_Brand_Analysis.py             # Brand price analysis
│   ├── 4_Mileage_vs_Price.py          # Mileage correlation analysis
│   ├── 5_Year_vs_Price.py             # Vehicle age analysis
│   ├── 6_Fuel_Type_&_Transmission.py  # Fuel/transmission analysis
│   └── 7_Model_Analysis.py            # Model-specific analysis
└── .gitignore                          # Git ignore file
```

## 🔧 Setup and Installation

### Prerequisites
- Python 3.8+
- Google Cloud Account with BigQuery access
- Service account credentials for BigQuery

### Installation Steps

1. **Clone the repository**
   ```bash
   git clone https://github.com/Kholekile2/BIA715_DataExploration.git
   cd BIA715_DataExploration
   ```

2. **Install required packages**
   ```bash
   pip install streamlit pandas plotly google-cloud-bigquery Pillow db-dtypes
   ```

3. **Configure BigQuery Credentials**
   - Place your Google Cloud service account JSON file in the project directory
   - Update the file path in each analysis page:
   ```python
   os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = "path/to/your/credentials.json"
   ```

4. **Run the application**
   ```bash
   streamlit run Sign_In.py
   ```

5. **Access the dashboard**
   - Open your browser and navigate to `http://localhost:8501`
   - Create an account or use the default credentials (admin@example.com / 1234)

## 🔐 Security Notes

- **Service Account Keys**: Never commit your BigQuery service account JSON files to version control
- **Environment Variables**: Consider using environment variables for sensitive configuration
- **Authentication**: The current authentication system is for demonstration purposes

## 📈 Usage

1. **Sign In/Register**: Create an account or log in to access the dashboard
2. **Explore Data**: Use the navigation menu to access different analytical views
3. **Interactive Analysis**: Interact with charts and filters to explore specific data segments
4. **Profile Management**: Update your profile information in the Home section

## 🤝 Contributing

This project is part of the BIA715 course. For contributions or issues, please follow the course guidelines.

## 📧 Contact

For questions about this project, please contact through the course communication channels.

---

**Note**: This application requires active Google BigQuery credentials and an internet connection to function properly.