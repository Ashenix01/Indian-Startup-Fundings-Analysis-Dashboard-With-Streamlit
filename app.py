import streamlit as st
import pandas as pd
import numpy as np

import matplotlib.pyplot as plt


st.set_page_config(layout='wide', page_title='StartUp & Investment Analysis')

df = pd.read_csv('startup_cleaned.csv')

if 'date' in df.columns:
    df['date'] = pd.to_datetime(df['date'], errors='coerce')

startup_list = sorted(set(df['startup'].str.split(',').sum()))
investor_list = sorted(set(df['investor'].str.split(',').sum()))

if 'show_overall_analysis' not in st.session_state:
    st.session_state.show_overall_analysis = False
if 'show_investor_details' not in st.session_state:
    st.session_state.show_investor_details = False
if 'show_startup_details' not in st.session_state:
    st.session_state.show_startup_details = False
if 'selected_investor' not in st.session_state:
    st.session_state.selected_investor = None
if 'selected_startup' not in st.session_state:
    st.session_state.selected_startup = None
if 'show_monthly_analysis' not in st.session_state:
    st.session_state.show_monthly_analysis = False

def loadData(yearChoice, option):
    col9, col10 = st.columns(2)
    
    startups = df.groupby(['year', 'month'])['startup'].count().reset_index()
    amount = df.groupby(['year', 'month'])['amount(cr)'].sum().reset_index() 
    
    if yearChoice in [2015, 2016, 2017, 2018, 2019, 2020]:
        if option == 'Startups Funded':
            st.subheader('Month-Wise Startups Funded')
            temp_df = startups[startups['year'] == yearChoice].sort_values(by='month', ascending=True)[['month', 'startup']].set_index('month')
            with col9:
                fig7, x7 = plt.subplots(figsize=(10, 6))
                x7.plot(temp_df.index.astype(str), temp_df.values, marker='o', linewidth=2)
                plt.ylabel('Number of Startups Funded')
                plt.xlabel('Month')
                plt.title(f'Startups Funded in {yearChoice}', fontweight='bold')
                plt.grid(True, alpha=0.3)
                plt.xticks(rotation=45)
                st.pyplot(fig7)
            with col10:
                st.dataframe(temp_df.style.highlight_max(axis=0, color='lightgreen'))
        else:
            st.subheader('Month-Wise Amount Invested')
            temp_df = amount[amount['year'] == yearChoice].sort_values(by='month', ascending=True)[['month', 'amount(cr)']].set_index('month')
            with col9:
                fig8, x8 = plt.subplots(figsize=(10, 6))
                x8.plot(temp_df.index.astype(str), temp_df.values, marker='s', linewidth=2, color='green')
                plt.ylabel('Amount Invested (Cr)')
                plt.xlabel('Month')
                plt.title(f'Investment in {yearChoice}', fontweight='bold')
                plt.grid(True, alpha=0.3)
                plt.xticks(rotation=45)
                st.pyplot(fig8)
            with col10:
                st.dataframe(temp_df.style.highlight_max(axis=0, color='lightgreen'))
    
    elif yearChoice == 'All':
        startups['x_axis'] = startups['month'].astype(str) + '-' + startups['year'].astype(str)
        amount['x_axis'] = amount['month'].astype(str) + '-' + amount['year'].astype(str)
        
        if option == 'Startups Funded':
            st.subheader('Month-Wise Startups Funded (All Years)')
            temp_df = startups[['x_axis', 'startup']].set_index('x_axis')
            with col9:
                fig8, x8 = plt.subplots(figsize=(12, 6))
                x8.plot(temp_df.index.astype(str), temp_df.values, linewidth=2, alpha=0.8)
                plt.ylabel('Number of Startups Funded')
                plt.xlabel('Month-Year')
                plt.title('Startups Funded Over Time', fontweight='bold')
                plt.grid(True, alpha=0.3)
                plt.xticks(rotation=90)
                st.pyplot(fig8)
            with col10:
                st.dataframe(temp_df)
        else:
            st.subheader('Month-Wise Amount Invested (All Years)')
            temp_df = amount[['x_axis', 'amount(cr)']].set_index('x_axis')
            with col9:
                fig8, x8 = plt.subplots(figsize=(12, 6))
                x8.plot(temp_df.index.astype(str), temp_df.values, linewidth=2, color='darkgreen', alpha=0.8)
                plt.ylabel('Amount Invested (Cr)')
                plt.xlabel('Month-Year')
                plt.title('Investment Over Time', fontweight='bold')
                plt.grid(True, alpha=0.3)
                plt.xticks(rotation=90)
                st.pyplot(fig8)
            with col10:
                st.dataframe(temp_df)

def load_investor_details(investor):
    st.title(f"Investor: {investor}")
    
    investor_mask = df['investor'].str.contains(investor, case=False, na=False)
    temp = df[investor_mask].copy()
    
    if temp.empty:
        st.warning(f"No investments found for {investor}")
        return
    
    if 'date' in temp.columns:
        temp = temp.set_index('date')
    
    st.subheader('All Investments')
    display_cols = ['startup', 'vertical', 'subvertical', 'city', 'investor', 'round', 'amount(cr)']
    display_cols = [col for col in display_cols if col in temp.columns]
    st.dataframe(temp[display_cols])
    
    col1, col2 = st.columns(2)
    series = temp.groupby('startup')['amount(cr)'].sum().sort_values(ascending=False)
    
    with col1:
        st.subheader('Startup-wise Investment')
        fig, x = plt.subplots(figsize=(10, 6))
        top_5 = series.head(5)
        x.bar(range(len(top_5)), top_5.values, color='orange', alpha=0.8)
        plt.ylabel('Investment in Crores')
        plt.xlabel('Startups')
        plt.title(f'Top 5 Startups by {investor}', fontsize=14, fontweight='bold')
        plt.xticks(range(len(top_5)), top_5.index, rotation=45, ha='right')
        plt.tight_layout()
        st.pyplot(fig)
    
    with col2:
        st.subheader('Invested in Startups')
        st.dataframe(series.head(10).reset_index().rename(columns={'amount(cr)': 'Total Investment (Cr)'}))
    
    col3, col4 = st.columns(2)
    sectorInvestment = temp.groupby('vertical')['amount(cr)'].sum().sort_values(ascending=False)
    
    with col3:  
        st.subheader('Sector-wise Investment')  
        fig2, x2 = plt.subplots(figsize=(10, 6))
        top_5_sectors = sectorInvestment.head(5)
        x2.bar(range(len(top_5_sectors)), top_5_sectors.values, color='red', alpha=0.8)
        plt.ylabel('Investment in Crores')
        plt.xlabel('Sector')
        plt.title(f'Top 5 Sectors by {investor}', fontsize=14, fontweight='bold')
        plt.xticks(range(len(top_5_sectors)), top_5_sectors.index, rotation=45, ha='right')
        plt.tight_layout()
        st.pyplot(fig2)
    
    with col4:
        st.subheader('Invested in Sectors')
        st.dataframe(sectorInvestment.head(10).reset_index().rename(columns={'amount(cr)': 'Total Investment (Cr)'}))
    
    col5, col6 = st.columns(2)
    
    with col5:
        if len(sectorInvestment) > 0:
            fig3, x3 = plt.subplots(figsize=(8, 6))
            x3.pie(sectorInvestment.head(5).values, 
                  labels=sectorInvestment.head(5).index, 
                  autopct='%0.01f%%',
                  startangle=90,
                  colors=plt.cm.Set3(np.arange(len(sectorInvestment.head(5)))))
            plt.title(f'Major Investment Sectors of {investor}', fontsize=12, fontweight='bold')
            st.pyplot(fig3)
    
    roundInvestment = temp.groupby('round')['amount(cr)'].sum().sort_values(ascending=False)
    
    with col6:
        if len(roundInvestment) > 0:
            st.subheader('Round-wise Investment')
            fig4, x4 = plt.subplots(figsize=(8, 6))
            x4.pie(roundInvestment.head(5).values, 
                  labels=roundInvestment.head(5).index, 
                  autopct='%0.01f%%',
                  startangle=90,
                  colors=plt.cm.Paired(np.arange(len(roundInvestment.head(5)))))
            plt.title(f'Major Investment Stages of {investor}', fontsize=12, fontweight='bold')
            st.pyplot(fig4)
    
    col7, col8 = st.columns(2)
    cityInvestment = temp.groupby('city')['amount(cr)'].sum().sort_values(ascending=False).head(10)
    
    with col7:
        if len(cityInvestment) > 0:
            st.subheader('City-wise Investment')
            fig5, x5 = plt.subplots(figsize=(10, 6))
            x5.barh(range(len(cityInvestment)), cityInvestment.values, color='skyblue', alpha=0.8)
            plt.xlabel('Investment in Crores')
            plt.title(f'Cities with Major Investment by {investor}', fontsize=12, fontweight='bold')
            plt.yticks(range(len(cityInvestment)), cityInvestment.index)
            plt.gca().invert_yaxis()
            plt.tight_layout()
            st.pyplot(fig5)
    
    with col8:
        st.subheader('Invested in Cities')
        st.dataframe(cityInvestment.reset_index().rename(columns={'amount(cr)': 'Total Investment (Cr)'}))
    
    col9, col10 = st.columns(2)
    if 'year' in temp.columns:
        yearWiseInvestment = temp.groupby('year')['amount(cr)'].sum().sort_index()
        
        with col9:
            st.subheader('Year-wise Investment')
            fig6, x6 = plt.subplots(figsize=(10, 6))
            x6.plot(yearWiseInvestment.index.astype(str), yearWiseInvestment.values, 
                   marker='o', linewidth=2, markersize=8, color='purple')
            plt.ylabel('Investment in Crores')
            plt.xlabel('Year')
            plt.title(f'Investment Trend by {investor}', fontweight='bold')
            plt.grid(True, alpha=0.3)
            plt.xticks(rotation=45)
            plt.tight_layout()
            st.pyplot(fig6)
        
        with col10:
            st.subheader('Invested by Year')
            st.dataframe(yearWiseInvestment.reset_index().rename(columns={'amount(cr)': 'Total Investment (Cr)'}))

def load_startup_details(startup):
    st.title(f"Startup: {startup}")
    
    startup_mask = df['startup'].str.contains(startup, case=False, na=False)
    startup_data = df[startup_mask].copy()
    
    if startup_data.empty:
        st.warning(f"No data found for {startup}")
        return
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        total_investment = startup_data['amount(cr)'].sum()
        st.metric("Total Investment", f"₹{total_investment:,.0f} Cr")
    
    with col2:
        rounds = startup_data['round'].nunique() if 'round' in startup_data.columns else 0
        st.metric("Funding Rounds", rounds)
    
    with col3:
        investors = len(set(','.join(startup_data['investor'].dropna()).split(',')))
        st.metric("Total Investors", investors)
    
    st.subheader('All Funding Rounds')
    display_order = ['date', 'investor', 'round', 'amount(cr)', 'vertical', 'city']
    display_order = [col for col in display_order if col in startup_data.columns]
    
    if 'date' in startup_data.columns:
        startup_data = startup_data.sort_values('date', ascending=False)
    
    st.dataframe(startup_data[display_order].reset_index(drop=True))

def load_overall_analysis():
    st.title('Overall Analysis')
    
    total = df['amount(cr)'].sum()
    max_investment = df.groupby('startup')['amount(cr)'].sum().max()
    avg_investment = df['amount(cr)'].mean()
    startups_funded = len(startup_list)
    investors_count = len(investor_list)
    
    col1, col2, col3, col4, col5 = st.columns(5)
    
    with col1:
        st.metric('Total Investment', f'₹{int(np.round(total)):,} Cr')
    
    with col2:
        st.metric('Max Investment in a Startup', f'₹{int(np.round(max_investment)):,} Cr')
    
    with col3:
        st.metric('Avg Investment', f'₹{int(np.round(avg_investment)):,} Cr')
    
    with col4:
        st.metric('Total Startups', f'{startups_funded:,}')
    
    with col5:
        st.metric('Total Investors', f'{investors_count:,}')
    
    st.header('Month-by-Month Analysis')
    
    year_choice = st.selectbox(
        'Select Year', 
        ['All', 2015, 2016, 2017, 2018, 2019, 2020], 
        key='year_select'
    )
    option_choice = st.selectbox(
        'Choose Option', 
        ['Startups Funded', 'Amount Invested'], 
        key='option_select'
    )
    
    if st.button('Show Analysis', key='show_analysis_btn', type='primary'):
        st.session_state.show_monthly_analysis = True
        st.session_state.year_choice = year_choice
        st.session_state.option_choice = option_choice

    if st.session_state.get('show_monthly_analysis', False):
        year_to_show = st.session_state.get('year_choice', year_choice)
        option_to_show = st.session_state.get('option_choice', option_choice)
        loadData(year_to_show, option_to_show)

st.sidebar.title('Startup Funding Analysis')
st.sidebar.markdown("---")

option = st.sidebar.radio(
    'Select Analysis Type', 
    ['Overall Analysis', 'StartUp', 'Investor'],
    key='main_nav'
)

if option != 'Overall Analysis' and st.session_state.show_overall_analysis:
    st.session_state.show_overall_analysis = False
    st.session_state.show_monthly_analysis = False

if option != 'StartUp' and st.session_state.show_startup_details:
    st.session_state.show_startup_details = False

if option != 'Investor' and st.session_state.show_investor_details:
    st.session_state.show_investor_details = False

if option == 'Overall Analysis':
    st.session_state.show_overall_analysis = True
    load_overall_analysis()
    
elif option == 'StartUp':
    st.title('Startup Analysis')
    
    selected_startup = st.sidebar.selectbox(
        'Select Startup', 
        startup_list,
        key='startup_select'
    )
    
    st.session_state.selected_startup = selected_startup
    
    if st.sidebar.button('Find Startup Details', key='startup_details_btn', type='primary'):
        st.session_state.show_startup_details = True
    
    if st.session_state.show_startup_details and st.session_state.selected_startup:
        load_startup_details(st.session_state.selected_startup)
    
else:
    st.title('Investor Analysis')
    
    selected_investor = st.sidebar.selectbox(
        'Select Investor', 
        investor_list,
        key='investor_select'
    )
    
    st.session_state.selected_investor = selected_investor
    
    if st.sidebar.button('Find Investor Details', key='investor_details_btn', type='primary'):
        st.session_state.show_investor_details = True
    
    if st.session_state.show_investor_details and st.session_state.selected_investor:
        load_investor_details(st.session_state.selected_investor)