import streamlit as st
import requests
import pandas as pd  # Chart ke liye zaroori library
from bs4 import BeautifulSoup

# --- Page Setup ---
st.set_page_config(page_title="DataVerse-X Dashboard", page_icon="📈")

# --- Header ---
st.title("DataVerse-X Intelligence Tool 📊")
st.write("Live Price Tracking & Profit Calculation System")

# --- Sidebar ---
st.sidebar.header("Settings")
currency_symbol = st.sidebar.text_input("Currency Symbol to remove", "£")

# --- Inputs ---
col1, col2 = st.columns(2)
with col1:
    default_url = "http://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html"
    url = st.text_input("1. Competitor Product Link:", default_url)
with col2:
    my_cost = st.number_input("2. Aapki Cost (Khareed) kya hai?", value=40.0)

# --- Button Logic ---
if st.button("Analyze Profit Now 🚀"):
    if url:
        try:
            with st.spinner('Checking Data...'):
                # 1. Scrape Data
                headers = {'User-Agent': 'Mozilla/5.0'}
                response = requests.get(url, headers=headers)
                soup = BeautifulSoup(response.content, 'html.parser')
                
                # 2. Extract Details
                title = soup.find('h1').text
                price_text = soup.find('p', class_='price_color').text
                
                # Clean Price (£51.77 -> 51.77)
                clean_price = float(price_text.replace(currency_symbol, ''))
                
                # 3. Calculation
                profit = clean_price - my_cost
                
                # 4. Show Results
                st.markdown("---")
                st.subheader(f"Product: {title}")
                
                m1, m2, m3 = st.columns(3)
                m1.metric("Market Price", f"{currency_symbol}{clean_price}")
                m2.metric("Your Cost", f"{currency_symbol}{my_cost}")
                m3.metric("Margin", f"{profit:.2f}")

                # --- VISUALIZATION (Simple Chart) ---
                st.write("### 📊 Visual Comparison")
                
                # Simple Data for Chart
                chart_data = pd.DataFrame({
                    "Price Type": ["Market Price", "My Cost"],
                    "Value": [clean_price, my_cost]
                })
                
                # Chart Draw karna
                st.bar_chart(chart_data.set_index("Price Type"))

                # --- Decision ---
                st.markdown("---")
                if profit > 0:
                    st.success(f"✅ Safe to sell! Profit: {profit:.2f}")
                elif profit < 0:
                    st.error(f"⚠️ DO NOT SELL! Loss: {profit:.2f}")
                else:
                    st.warning("No Profit, No Loss.")
            
        except Exception as e:
            st.error(f"Error: {e}")
            st.info("Tip: Terminal mein check karein 'pip install pandas' install hai ya nahi?")
    else:
        st.warning("Link enter karein.")

# --- Footer ---
st.markdown("---")
st.caption("Powered by DataVerse-X")