# ✈️ Customer Voice Dashboard

A simple and interactive visualization tool built with **Python** and **Streamlit** to analyze customer reviews of airlines.  
The tool performs sentiment analysis (Positive/Negative/Neutral) on textual reviews and provides interactive charts and rankings for quick insights.  
Live Demo: https://ethereum-wallet-manager.vercel.ap
---

## 📌 Features
- **Data Import**: Load customer reviews from a CSV file.  
- **Sentiment Analysis**: Automatically classify reviews using TextBlob.  
- **Interactive Dashboard**:  
  - Filter reviews by airline.  
  - View sentiment distribution (pie chart).  
  - Rank airlines by service and comfort scores.  
- **Open Source**: Fully customizable and extendable.  

---

## 🛠️ Requirements
- Python 3.9 or higher  
- Install dependencies:
  ```bash
  pip install pandas textblob streamlit matplotlib
  ```

---

## 🚀 How to Run
1. Clone this repository:
   ```bash
   git clone https://github.com/your-username/customer-voice-dashboard.git
   cd customer-voice-dashboard
   ```
2. Place your dataset file `airline_reviews.csv` in the project folder.  
   - Example dataset is already included for testing.  
3. Run the application:
   ```bash
   streamlit run app.py
   ```
4. Open the link shown in the terminal (usually http://localhost:8501).  

---

## 📂 Project Structure
```
project/
│── app.py               # Main application code
│── airline_reviews.csv  # Sample dataset
│── README.md            # Documentation
```

---

## 📊 Example Dataset
The sample CSV file contains columns:
- `Airline` → Airline name  
- `Review` → Customer review text  
- `Service` → Service rating (1–5)  
- `Comfort` → Comfort rating (1–5)  

---

## 🖼️ Screenshots

### Dashboard Home
*(Shows the main title and airline filter dropdown)*

### Sentiment Distribution
*(Pie chart displaying Positive/Negative/Neutral reviews)*

### Service Ranking
*(Bar chart ranking airlines by average service score)*

### Comfort Ranking
*(Bar chart ranking airlines by average comfort score)*

---

## 🔮 Future Improvements
- Export filtered results to CSV/Excel/PDF.  
- Add more advanced NLP models for sentiment analysis.  
- Support multilingual datasets.  
- Deploy on Streamlit Cloud for public access.  

---

## 📜 License
This project is licensed under the MIT License – feel free to use, modify, and share.  

---

If you need any further help or have any other questions I will be happy to help.
## Contact
  avrmicrotech@gmail.com