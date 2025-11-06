import pandas as pd
import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords

# Download necessary NLTK resources
nltk.download('punkt')
nltk.download('stopwords')

# Load datasets and clean whitespace from key columns
batting_summary = pd.read_csv('t20_csv_files/BATTING_SUMMARY.csv')
bowling_summary = pd.read_csv('t20_csv_files/BOWLING_SUMMARY.csv')
match_summary = pd.read_csv('t20_csv_files/MATCH_SUMMARY.csv')
player_info = pd.read_csv('t20_csv_files/PLAYER_INFO_W_IMGS.csv')


# Define stop words
stop_words = set(stopwords.words('english'))

# Function to preprocess the user's query
def preprocess_query(query):
    words = word_tokenize(query.lower())
    return [word for word in words if word.isalnum() and word not in stop_words]

# Query function for getting top scorers in a specific match
def get_top_scorer(match_id):
    match_batting = batting_summary[batting_summary['match_id'] == match_id]
    if not match_batting.empty:
        top_scorer = match_batting.loc[match_batting['runs'].idxmax()]
        return {
            "batsmanName": top_scorer['batsmanName'],
            "team": top_scorer['teamInnings'],
            "runs": top_scorer['runs'],
            "balls": top_scorer['balls'],
            "strikeRate": top_scorer['SR']
        }
    return "Match ID not found in batting data."

# Query function to get the best bowler in a specific match
def get_best_bowler(match_id):
    match_bowling = bowling_summary[bowling_summary['match_id'] == match_id]
    if not match_bowling.empty:
        best_bowler = match_bowling.loc[match_bowling['wickets'].idxmax()]
        return {
            "bowlerName": best_bowler['bowlerName'],
            "team": best_bowler['bowlingTeam'],
            "wickets": best_bowler['wickets'],
            "economy": best_bowler['economy'],
            "overs": best_bowler['overs']
        }
    return "Match ID not found in bowling data."

# Query function to get match result between two teams
def get_match_result(team1, team2):
    match = match_summary[((match_summary['team1'] == team1) & (match_summary['team2'] == team2)) |
                          ((match_summary['team1'] == team2) & (match_summary['team2'] == team1))]
    if not match.empty:
        result = match.iloc[0]
        return {
            "winner": result['winner'],
            "margin": result['margin'],
            "ground": result['ground'],
            "date": result['matchDate']
        }
    return "Match between the specified teams not found."

# Query function to get statistics for a specific player
def get_player_statistics(name):
    # Batting stats
    player_batting = batting_summary[batting_summary['batsmanName'] == name]
    # Bowling stats
    player_bowling = bowling_summary[bowling_summary['bowlerName'] == name]

    batting_data = player_batting[['match', 'teamInnings', 'runs', 'balls', 'SR', 'out/not_out']].to_dict(orient='records')
    bowling_data = player_bowling[['match', 'bowlingTeam', 'overs', 'runs', 'wickets', 'economy']].to_dict(orient='records')

    return {
        "batting": batting_data if not player_batting.empty else "No batting data available.",
        "bowling": bowling_data if not player_bowling.empty else "No bowling data available."
    }

# Running the chatbot
print("Welcome to the ICC T20 Cricket World Cup 2022 Chatbot!")
print("What would you like to know?")
print("1. Top scorer in a particular match")
print("2. Match result between two teams")
print("3. Best bowler in a particular match")
print("4. Player statistics")

while True:
    user_choice = input("\nSelect an option (1-4) or type 'exit' to quit: ")
    
    if user_choice.lower() in ["exit", "quit"]:
        print("Chatbot: Goodbye!")
        break
    
    if user_choice == "1":
        match_id = input("Please enter the match ID: ")
        response = get_top_scorer(match_id)
        print("Chatbot: Here is the top scorer for this match:")
        print(response)
    
    elif user_choice == "2":
        team1 = input("Please enter the name of the first team: ")
        team2 = input("Please enter the name of the second team: ")
        response = get_match_result(team1, team2)
        print("Chatbot: Here is the match result between the teams:")
        print(response)
    
    elif user_choice == "3":
        match_id = input("Please enter the match ID: ")
        response = get_best_bowler(match_id)
        print("Chatbot: Here is the best bowler for this match:")
        print(response)
    
    elif user_choice == "4":
        player_name = input("Please enter the player's name: ")
        response = get_player_statistics(player_name)
        print("Chatbot: Here are the statistics for the player:")
        print(response)
    
    else:
        print("Chatbot: Invalid selection. Please choose a number between 1 and 4.")
