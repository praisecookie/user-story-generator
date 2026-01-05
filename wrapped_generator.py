import matplotlib.pyplot as plt
import pandas as pd

#  User App Usage
user_data = {
    'Activity': ['Coding', 'Meetings', 'Deep Work', 'Debugging', 'Learning'],
    'Hours_Spent': [450, 120, 300, 150, 80], # Yearly hours
    'Productivity_Score': [9, 4, 10, 7, 8]
}

df = pd.DataFrame(user_data)

# The Story Engine
def generate_wrapped_card(dataframe, user_name="Mailbird"):
    """
    Generates a visual summary of the year's productivity.
    """
    
    dataframe = dataframe.sort_values('Hours_Spent', ascending=True) # sorted by hours
    
    plt.figure(figsize=(10, 6))
    
    plt.style.use('dark_background') 
    
    bars = plt.barh(dataframe['Activity'], dataframe['Hours_Spent'], color='#1DB954')
    
    
    plt.title(f"2024 UNWRAPPED: {user_name}", fontsize=18, fontweight='bold', color='white')
    plt.xlabel("Hours Invested", fontsize=12)
    
    # personality type logic
    top_activity = dataframe.iloc[-1]['Activity']
    if top_activity == 'Coding':
        archetype = "The Builder 🛠️"
    elif top_activity == 'Meetings':
        archetype = "The Manager 👔"
    else:
        archetype = "The Strategist 🧠"
        
    print(f"--- GENERATING STORY FOR {user_name.upper()} ---")
    print(f"Top Activity: {top_activity}")
    print(f"User Archetype: {archetype}")
    
    plt.show()


generate_wrapped_card(df, "Mailbird")
