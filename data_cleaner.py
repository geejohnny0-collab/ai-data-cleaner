import pandas as pd

# This agent automates the "cleaning" of messy company data
def ai_data_wash():
    print("🤖 Agent starting: Cleaning messy lead data...")
    
    # Example messy data (usually this would come from an Excel/CSV)
    raw_data = {
        'Name': [' johnny ', 'UNCLE', 'johnny', '  Alice  ', 'ALICE'],
        'Email': ['G@GMAIL.COM', 'UNCLE@WORK.COM', 'g@gmail.com', 'ALICE@STUFF.NET', 'alice@stuff.net']
    }
    
    df = pd.DataFrame(raw_data)

    # The AI-inspired 'Scrub' Logic
    df['Name'] = df['Name'].str.strip().str.title()
    df['Email'] = df['Email'].str.strip().str.lower()
    
    # Remove duplicates (This is what they pay for!)
    clean_df = df.drop_duplicates()

    print("✅ Data Scrub Complete. Final Results:")
    print(clean_df)
    
    # In a real job, you'd save it: clean_df.to_csv('cleaned_leads.csv')
    return clean_df

if __name__ == "__main__":
    ai_data_wash()